from typing import Self
from days.lib.common import get_file

class Coordinate:
  x: int
  y: int

  def __init__(self, x, y):
    self.x = x
    self.y = y

  def __str__(self):
    return f"[{self.x}, {self.y}]"

  def parse(inp):
    [x,y] = inp.split(',')
    return Coordinate(int(x),int(y))

  def flip(self):
    return Coordinate(self.x * -1, self.y * -1)

  def combine(self, coord: Self):
    self.x = self.x + coord.x
    self.y = self.y + coord.y
    return self

  def sub(self, coord: Self):
    return Coordinate(self.x - coord.x, self.y - coord.y)

  def add(self, coord: Self):
    return Coordinate(self.x + coord.x, self.y + coord.y)

  def div(self, divisor):
    return Coordinate(int(self.x/divisor), int(self.y/divisor))

  def mul(self, multiplier):
    return Coordinate(self.x*multiplier, self.y*multiplier)

  def abs(self):
    return Coordinate(abs(self.x), abs(self.y))

  def find_midpoint(self, coord):
    return self.add(coord).div(2)

class Location:
  name: str

  # A is at location XY
  coord: Coordinate | None

  # A is offset from B
  # A is at B+offset
  offset: set[tuple[Self, Coordinate]]

  # C is between A and B
  # C is at (A-B)/2
  between: set[tuple[Self, Self]]

  # C is between A and B
  # A is at C+B-C
  related_to: set[tuple[Self, Self, Self]]

  def __init__(self, name):
    self.name = name
    self.coord = None
    self.offset = set()
    self.between = set()
    self.related_to = set()

  def __str__(self):
    val = f"{self.name}, {self.coord}"

    if len(self.offset):
      for o in self.offset:
        val += f", {o[0].coord or o[0].name} offset {o[1]}"

    if len(self.between):
      for o in self.between:
        val += f", ({o[0].coord} {o[0].name} <-> {o[1].coord} {o[1].name})"

    if len(self.related_to):
      for o in self.related_to:
        val += f", ({o[0].coord} {o[0].name} <-> {o[1].coord} {o[1].name} <-> {o[2].coord} {o[2].name})"

    return val

def insert_node(key, nodes):
  tar_node = nodes.get(key)
  if not tar_node:
    tar_node = Location(key)
    nodes[key] = tar_node

  return tar_node

def insert_location(location: Location, nodes: dict[str, Location]):
  node = nodes.get(location.name)
  if node:
    node = nodes[location.name]
    node.coord = location.coord or node.coord
    node.offset = node.offset.union(location.offset)
    node.between = node.between.union(location.between)
    node.related_to = node.related_to.union(location.related_to)
  else:
    nodes[location.name] = location

def parse_row(input: str, nodes: dict[str, Location] = dict()):
  location = None

  if input.find(" is at ") != -1:
    [key, target] = input.split(" is at ")

    location = Location(key)
    location.coord = Coordinate.parse(target)

  elif input.find(" from ") != -1:
    [key, target] = input.split(" is ")
    [coord, t_key] = target.split(" from ")

    location = Location(key)
    offset = Coordinate.parse(coord)
    location.offset.add((insert_node(t_key, nodes), offset))
    nodes[t_key].offset.add((location, offset.flip()))

  elif input.find("between") > -1:
    [key, target] = input.split(" is between ")
    [left, right] = target.split(" and ")

    location = Location(key)
    location.between.add((insert_node(left, nodes), insert_node(right, nodes)))
    nodes[left].related_to.add((nodes[left], location, nodes[right]))
    nodes[right].related_to.add((nodes[left], location, nodes[right]))

  # if location:
  #   print(location)

  insert_location(location, nodes)
  return location

def p1(target:str, instructions: str):
  nodes: dict[str, Location] = dict()
  for i in instructions.splitlines():
    parse_row(i, nodes)

  not_solved = set([key for key, value in nodes.items() if not value.coord])
  print(len(not_solved))

  iter = 0
  while len(not_solved):
    still_not_solved = set()
    for key in not_solved:
      current = nodes[key]

      for o in current.offset:
        if o[0].coord:
          current.coord = o[1].combine(o[0].coord)
          break

      if current.coord: continue

      for b in current.between:
        if b[0].coord and b[1].coord:
          current.coord = b[0].coord.find_midpoint(b[1].coord)
          break

      if current.coord: continue

      for rel in current.related_to:
        ind = [key.name for key in rel].index(current.name)
        if ind == 0 and rel[1].coord and rel[2].coord:
          current.coord = rel[1].coord.mul(2).sub(rel[2].coord)
          break

        if ind == 2 and rel[0].coord and rel[1].coord:
          current.coord = rel[1].coord.mul(2).sub(rel[0].coord)
          break

      if not current.coord:
        still_not_solved.add(current.name)

    not_solved = still_not_solved
    print(len(not_solved))

    if nodes.get(target).coord or iter > 50: break
    iter += 1

  for key in not_solved:
    print(nodes[key])

  return str(nodes.get(target).coord)

if __name__ == "__main__":
  instructions = get_file("./package/inputs/day7.txt")
  # print(p1("SHOVEL", instructions))
  print(p1("X", instructions))

