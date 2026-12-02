from collections import Counter
from functools import reduce
from project.days.lib.common import get_file

boxes = get_file("./inputs/day1.txt").splitlines()

counts = Counter(boxes).most_common()

def mul(list: list[tuple[str, int]]):
  return reduce(lambda result, cur: result * int(cur[0]), list, 1)

print(mul(counts[:3]))
print(mul(counts[-3:]))
