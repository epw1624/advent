from collections import Counter
from util import puzzle_input_as_lines

COLOURS = ["r", "o", "y", "g", "b", "v"]
MAX_DIST_ORDER = ["r", "v", "b", "g", "y", "o"]

def distance(c1, c2):
    index1, index2 = COLOURS.index(c1), COLOURS.index(c2)
    if index1 == index2:
        return 6
    elif index2 > index1:
        return index2 - index1
    else:
        return (len(COLOURS) - index1) + index2


if __name__ == "__main__":
    input = puzzle_input_as_lines("day02.txt")[0]
    colour_counts = Counter(input)
    maximized_input = ""
    for c in MAX_DIST_ORDER:
        maximized_input = maximized_input + (c * colour_counts[c])

    total_dist = 0
    curr = "r"

    for i, c in enumerate(maximized_input):
        dist = distance(curr, c)
        total_dist += distance(curr, c)
        curr = c

    print(total_dist)