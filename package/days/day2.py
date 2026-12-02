from collections import Counter
from days.lib.common import get_file

PATTERN = "roygbv"
PATTERN_LEN = len(PATTERN)

def p1(instructions):
  distance = 0
  current_index = 0
  while current_index < len(instructions):
    prev = PATTERN.index(instructions[current_index - 1]) if current_index != 0 else 0
    curr = PATTERN.index(instructions[current_index])
    distance += (curr - prev) % PATTERN_LEN or PATTERN_LEN
    current_index += 1

  return distance

def p2(instructions):
  distance = 0
  pool = Counter(instructions)
  index = 0
  while pool.total() > 0:
    for i in range(PATTERN_LEN - 1):
      next = (index - i) % PATTERN_LEN
      next_key = PATTERN[next]
      if pool.get(next_key) and pool.get(next_key) > 0:
        pool.subtract(next_key)
        break

    distance += (next - index) % PATTERN_LEN or PATTERN_LEN
    index = next

  return distance

if __name__ == "__main__":
  instructions = get_file("./package/inputs/day2.txt")
  print(p1(instructions))
  print(p2(instructions))
