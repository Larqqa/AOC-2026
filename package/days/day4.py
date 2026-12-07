from collections import Counter
import sys

from days.lib.common import get_file

COLORS = "roygbv"

def find_shortest_repeating(input:str):
  pattern_len = 1
  while pattern_len <= len(input):
    if len(input) == pattern_len: return pattern_len

    pattern = ""
    for _ in range(pattern_len):
      pattern += '?'

    index = 0
    conflict = False
    while index < len(input):
      for (i, c) in enumerate(input[index:index+pattern_len]):
        if pattern[i] == '?' and c != '?':
          pattern = pattern[:i] + c + pattern[i+1:]
        elif c == '?':
          continue
        elif pattern[i] != c:
          conflict = True
          break

      if conflict: break
      index += pattern_len
    if conflict: pattern_len += 1
    else: return pattern_len

def solve(instructions: str):
  total = 0
  for i in instructions.splitlines():
    total += find_shortest_repeating(i)
  return total

if __name__ == "__main__":
  instructions = get_file("./package/inputs/day4.txt")
  print(solve(instructions))
  print(solve(''.join(instructions.split())))
