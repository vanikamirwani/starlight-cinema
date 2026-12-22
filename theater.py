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
    return None


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
