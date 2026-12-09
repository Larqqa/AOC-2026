import unittest
from days.day7 import Coordinate, p1, parse_row

class TestRobot(unittest.TestCase):
  def test_1_1(self):
    self.assertEqual(str(parse_row("A is at 10606,13707", dict())), "A, [10606, 13707]")
    self.assertEqual(str(parse_row("B is +17,-161 from A", dict())), "B, None, A offset [17, -161]")
    self.assertEqual(str(parse_row("C is between F and B", dict())), "C, None, (F <-> B)")

    nodes = dict()
    parse_row("A is at 10606,13707", nodes)
    self.assertEqual(str(nodes['A']), "A, [10606, 13707]")

    parse_row("B is +17,-161 from A", nodes)
    self.assertEqual(str(nodes['B']), "B, None, [10606, 13707] offset [17, -161]")
    self.assertEqual(str(nodes['A']), "A, [10606, 13707], B offset [-17, 161]")

    parse_row("C is between A and B", nodes)
    self.assertEqual(str(nodes['C']), "C, None, ([10606, 13707] <-> B)")
    self.assertEqual(str(nodes['A']), "A, [10606, 13707], B offset [-17, 161], ([10606, 13707] <-> C <-> B)")
    self.assertEqual(str(nodes['B']), "B, None, [10606, 13707] offset [17, -161], ([10606, 13707] <-> C <-> B)")

  def test_coord(self):
    left = Coordinate(10379,13888)
    right = Coordinate(10623,13546)

    self.assertEqual(str(left.add(right).div(2)), str(Coordinate(10501,13717)))
    self.assertEqual(str(right.add(left).div(2)), str(Coordinate(10501,13717)))

  def test_1_2(self):
    input = "A is at 10606,13707\nB is +17,-161 from A\nC is -91,+60 from D\nE is at 10379,13888\nG is +0,-0 from H\nSHOVEL is between F and C\nF is at 9960,13817\nD is between E and B"
    self.assertEqual(p1("SHOVEL", input), "[10185, 13797]")

if __name__ == '__main__':
  unittest.main()