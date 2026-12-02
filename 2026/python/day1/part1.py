from collections import Counter
from functools import reduce
from util import puzzle_input_as_lines

id_counts = Counter([int(line) for line in puzzle_input_as_lines("day01.txt")])
max_ids = sorted(id_counts, key=id_counts.get, reverse=True)[:3]
result = reduce(lambda x, y: x * y, max_ids)
print(result)

