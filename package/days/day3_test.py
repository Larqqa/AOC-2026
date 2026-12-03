import unittest
from days.day3 import p1, p2

class TestRobot(unittest.TestCase):
  def test_1_1(self):
    self.assertEqual(p1("#...#\n.....\n.....\n.....\n#...#"), 1)

  def test_1_2(self):
    self.assertEqual(p1("#####\n#####\n#####\n#####\n#####"), 30)

  def test_1_3(self):
    self.assertEqual(p1(".#..#\n.....\n.....\n.#..#\n....."), 1)

  def test_1_4(self):
    self.assertEqual(p1(".....\n.....\n.##..\n.##..\n....."), 1)

  def test_2_1(self):
    self.assertEqual(p2(".#...\n....#\n.....\n#....\n...#."), 1)

  def test_2_2(self):
    self.assertEqual(p2("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#.."), 6)

  def test_2_3(self):
    self.assertEqual(p2("#######\n#######\n#######\n#######\n#######\n#######\n#######"), 196)

if __name__ == '__main__':
  unittest.main()