# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    available = []

    # Go through each row
    for row in range(len(chart)):

        # Check every seat in the row
        for seat in range(len(chart[row])):

            if chart[row][seat] == "O":
                available.append((row + 1, seat + 1))

    return available


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []

    # Go through each row
    for row in range(len(chart)):

        # Check every possible starting seat
        for seat in range(len(chart[row]) - size + 1):

            # Check if all seats in the group are open
            if chart[row][seat:seat + size] == "O" * size:
                group = []

                # Add each seat in the group
                for i in range(size):
                    group.append((row + 1, seat + i + 1))

                spots.append(group)

    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    spots = all_spots(chart, size)
    best = None
    best_distance = float("inf")

    # Find the middle row of the theater
    middle_row = (len(chart) + 1) / 2

    for group in spots:
        row, seat = group[0]
        current_row = chart[row - 1]

        # Check for empty space on both sides
        left_space = seat == 1 or current_row[seat - 2] == "O"
        right_space = seat + size - 1 == len(current_row) or current_row[seat + size - 1] == "O"

        if left_space and right_space:

            # Find the middle of the row and group
            middle_seat = (len(current_row) + 1) / 2
            group_middle = seat + (size - 1) / 2

            # Calculate distance from the center
            distance = abs(row - middle_row) + abs(group_middle - middle_seat)

            # Check if this spot is closer
            if distance < best_distance:
                best = (row, seat)
                best_distance = distance

            # Handle ties
            elif distance == best_distance:
                if row > best[0]:
                    best = (row, seat)
                elif row == best[0] and seat < best[1]:
                    best = (row, seat)

    return best


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
# Mark seats as taken or open
def update_seats(chart, row, seat, size, symbol):
    current_row = chart[row - 1]
    start = seat - 1
    end = start + size

    chart[row - 1] = current_row[:start] + symbol * size + current_row[end:]


# Attempt to book seats for a group
def book_group(chart, seated, name, size):
    spot = best_spot(chart, size)

    if spot is not None:
        row, seat = spot
        update_seats(chart, row, seat, size, "X")
        seated[name] = spot
        return True

    return False


def run_night(chart, events):
    final_chart = chart.copy()
    seated = {}
    sizes = {}
    waitlist = []

    # Process each event in order
    for event in events:

        action = event[0]
        name = event[1]

        # Handle bookings
        if action == "book":
            size = event[2]
            sizes[name] = size

            if not book_group(final_chart, seated, name, size):
                waitlist.append(name)

        # Handle cancellations
        elif action == "cancel":

            if name in seated:
                row, seat = seated[name]
                size = sizes[name]

                # Reopen the group's seats
                update_seats(final_chart, row, seat, size, "O")

                del seated[name]
                del sizes[name]

                # Check the entire waitlist
                remaining = []

                for person in waitlist:
                    group_size = sizes[person]

                    if not book_group(final_chart, seated, person, group_size):
                        remaining.append(person)

                waitlist = remaining

            elif name in waitlist:
                waitlist.remove(name)
                del sizes[name]

    return final_chart, seated, waitlist

# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
# Find all valid spots and their distances from the center
def valid_spots(chart, size):
    spots = {}
    middle_row = (len(chart) + 1) / 2

    for group in all_spots(chart, size):
        row, seat = group[0]
        current_row = chart[row - 1]

        # Check for empty space on both sides
        left_space = seat == 1 or current_row[seat - 2] == "O"
        right_space = seat + size - 1 == len(current_row) or current_row[seat + size - 1] == "O"

        if left_space and right_space:

            # Calculate distance from the center
            middle_seat = (len(current_row) + 1) / 2
            group_middle = seat + (size - 1) / 2

            distance = abs(row - middle_row) + abs(group_middle - middle_seat)

            spots[(row, seat)] = distance

    return spots


def marathon_plan(shows, size):
    if not shows:
        return []

    plans = {}

    # Go through each movie
    for time, chart in shows:
        spots = valid_spots(chart, size)

        # Check if the group can fit
        if not spots:
            return None

        new_plans = {}

        for spot in spots:
            distance = spots[spot]

            # First movie requires no moves
            if not plans:
                new_plans[spot] = (0, distance, [spot])

            else:
                best = None

                # Compare all previous seating options
                for previous_spot in plans:
                    moves, total_distance, path = plans[previous_spot]

                    new_moves = moves

                    if previous_spot != spot:
                        new_moves += 1

                    new_distance = total_distance + distance

                    # Keep the plan with fewer moves
                    # Use distance to break ties
                    if best is None or (new_moves, new_distance) < best[:2]:
                        best = (new_moves, new_distance, path + [spot])

                new_plans[spot] = best

        plans = new_plans

    # Find the best overall plan
    best_plan = min(plans.values())

    return best_plan[2]


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
