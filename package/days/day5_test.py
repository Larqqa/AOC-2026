import unittest
from days.day5 import decToOctal, p1, get_display_value, p2

class TestRobot(unittest.TestCase):
  def test_1_1(self):
    self.assertEqual(get_display_value("[9][oct][bksp]"), 1)
  def test_1_2(self):
    self.assertEqual(get_display_value("[9][/2][/2]"), 2)
  def test_1_3(self):
    self.assertEqual(get_display_value("[9][*9][bksp]"), 8)
  def test_1_4(self):
    self.assertEqual(get_display_value("[9][oct][oct]"), 13)
  def test_1_5(self):
    self.assertEqual(get_display_value("[9][*9][1->9]"), 89)
  def test_1_6(self):
    self.assertEqual(get_display_value("[9][*9][*9]"), 729)

  def test_input(self):
    self.assertEqual(p1("[9] [*9] [/2] [1->9] [oct] [bksp]"), 4268)
  def test_input_2(self):
    self.assertEqual(p2("[9] [*9] [/2] [1->9] [oct] [bksp]"), 35332647)

  def test_octal(self):
    self.assertEqual(decToOctal(33), 41)

if __name__ == '__main__':
  unittest.main()