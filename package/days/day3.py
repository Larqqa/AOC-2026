from days.lib.common import get_file

class Point:
  x: int
  y: int

  def __init__(self, x, y):
    self.x = x
    self.y = y

  def get_index(self, width: int):
    return self.y * width + self.x

  def get_coord(index: int, width: int):
    return Point(int(index % width), int(index / width))

  def out_of_bounds(self, width: int, height: int):
    return self.x < 0 or width <= self.x or self.y < 0 or height <= self.y

def generate_tree_map(instructions: str):
  rows = instructions.splitlines()
  width = len(rows[0])
  height = len(rows)

  tree_map = "".join(rows)

  trees: Point = []
  for i, x in enumerate(tree_map):
    if x == '#': trees.append(Point.get_coord(i, width))

  return (width, height, tree_map, trees)

def p1(instructions: str):
  (width, height, tree_map, trees) = generate_tree_map(instructions)

  squares = 0
  for tree in trees:
    for x in range(tree.x + 1, width):
      if tree_map[Point(x, tree.y).get_index(width)] == '.': continue

      y_off = tree.y + (x - tree.x)
      if y_off >= height: continue

      if tree_map[Point(tree.x, y_off).get_index(width)] == '#' and tree_map[Point(x, y_off).get_index(width)] == '#':
        squares += 1

  return squares

def p2(instructions: str):
  (width, height, tree_map, trees) = generate_tree_map(instructions)

  squares = 0
  for tree in trees:
    for x in range(tree.x + 1, width):
      for y in range(tree.y, height):
        if tree_map[Point(x, y).get_index(width)] == '.': continue

        x_off = abs(tree.x - x)
        y_off = abs(tree.y - y)

        left_b = Point(tree.x - y_off, tree.y + x_off)
        if left_b.out_of_bounds(width, height): continue

        right_b = Point(x - y_off, y + x_off)
        if right_b.out_of_bounds(width, height): continue

        if tree_map[left_b.get_index(width)] == '#' and tree_map[right_b.get_index(width)] == '#':
          squares += 1

  return squares

if __name__ == "__main__":
  instructions = get_file("./package/inputs/day3.txt")
  print(p1(instructions))
  print(p2(instructions))
