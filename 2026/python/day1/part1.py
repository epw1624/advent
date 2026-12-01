from collections import Counter
from functools import reduce

with open("input.txt") as file:
    id_counts = Counter([int(line.rstrip()) for line in file])
    max_ids = sorted(id_counts, key=id_counts.get, reverse=True)[:3]
    print(max_ids)
    result = reduce(lambda x, y: x * y, max_ids)
    print(result)

