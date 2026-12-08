from collections import deque
from days.lib.common import get_file

def generate_graph(input):
  nodes = dict()
  for inp in input:
    tar = inp.split('-')
    key = tar[0]
    neighbors = tar[1].split(',')

    if nodes.get(key):
      nodes[key] = set(nodes.get(key).union(neighbors) if nodes.get(key) else neighbors)
    else:
      nodes[key] = set(neighbors)

    for neigh in neighbors:
        nodes[neigh] = set(nodes.get(neigh).union([key]) if nodes.get(neigh) else [key])

  return nodes

def solve(instructions: str):
  graph = generate_graph(instructions.splitlines())

  # Corners for debug
  # print([x for x in graph.items() if len(x[1]) == 2])

  grid = []

  # Only process edge nodes to find first full edge
  rest_keys = set([key for key, val in graph.items() if len(val) == 3 or len(val) == 2])
  current_key = next((key for key in rest_keys if key == '903'), None)

  # Starting corner for correct orientation is 903 towards 123
  while len(rest_keys):
    grid.append(current_key)
    rest_keys.remove(current_key)
    neighbors: set = graph[current_key]

    # Stop at second corner, edge found
    if len(grid) > 1 and len(neighbors) == 2: break

    current_key = next((key for key in neighbors if key in rest_keys), None) if len(grid) > 1 else '123'

  # Process internal nodes
  rest_keys = rest_keys.union([key for key, val in graph.items() if len(val) == 4])

  x = 0
  y = 1
  width = len(grid)

  # Scanline full grid by known edge
  while len(rest_keys):
    if x == width:
      x = 0
      y += 1

    top = graph[grid[(y-1) * width + x]]
    current_key = next((key for key in top if key in rest_keys), None)

    grid.append(current_key)
    rest_keys.remove(current_key)
    x += 1

  # Debug print grid
  # for y in range(0, width):
  #   row = ""
  #   for x in range(0, width):
  #     val = str(grid[y * width + x])
  #     row += val + (" " if len(val) == 1 else "") + (" " if len(val) == 2 or len(val) == 1 else "") + (" " if len(val) == 3 or len(val) == 2 or len(val) == 1 else "") + " "
  #   print(row)

  one_index = grid.index('1')
  target_index = grid.index('2026')
  x = int(target_index % width) + 47 - int(one_index % width)
  y = int(target_index / width) + 30 - int(one_index / width)

  return (grid[int(width/2) * width + int(width/2)], f"{x},{y}")

if __name__ == "__main__":
  instructions = get_file("./package/inputs/day6.txt")
  (p1, p2) = solve(instructions)
  print(p1)
  print(p2)
