import unittest
from days.day2 import p1, p2

class TestRobot(unittest.TestCase):
  def test_1_1(self):
    self.assertEqual(p1("roygbv"), 11)

  def test_1_2(self):
    self.assertEqual(p1("vbgyor"), 30)

  def test_1_3(self):
    self.assertEqual(p1("vvvvvv"), 35)

  def test_2_0(self):
    self.assertEqual(p2("rybryb"), 32)

  def test_2_1(self):
    self.assertEqual(p2("vrvbvg"), 33)

  def test_2_2(self):
    self.assertEqual(p2("groovyyoyo"), 55)

  def test_2_3(self):
    self.assertEqual(p2("roygbvroygbvroygbv"), 103)

if __name__ == '__main__':
  unittest.main()