from collections import deque
from enum import Enum
import itertools
from days.lib.common import get_file

Op = Enum('Op', [('APPEND', 1), ('MULTIPLY', 2), ('DIVIDE', 3), ('REPLACE', 4), ('OCTAL', 5), ('BACKSPACE', 6)])

def parse_buttons(val: str):
  instructions = val.replace('][', ' ').replace('[', '').replace(']', '').split(' ')
  buttons = []

  for ins in instructions:
    if ins == 'oct':
      buttons.append((Op.OCTAL, None))
    elif ins == 'bksp':
      buttons.append((Op.BACKSPACE, None))
    elif ins.find('*') != -1:
      buttons.append((Op.MULTIPLY, int(ins[-1:])))
    elif ins.find('/') != -1:
      buttons.append((Op.DIVIDE, int(ins[-1:])))
    elif ins.find("->") != -1:
      vals = ins.split("->")
      buttons.append((Op.REPLACE, (int(vals[0]), int(vals[1]))))
    else: buttons.append((Op.APPEND, int(ins)))

  return buttons

def decToOctal(n):
  octal = [0] * 100
  i = 0
  while (n != 0):
    octal[i] = n % 8
    n = int(n / 8)
    i += 1

  octal.reverse()
  return int(''.join(str(x) for x in octal))

def do_op(val, ins: Op, target = None):
  new_val = val
  match ins:
    case Op.APPEND:
      new_val = int(str(val) + str(target))
    case Op.MULTIPLY:
      new_val = val * target
    case Op.DIVIDE:
      new_val = int(val / target)
    case Op.REPLACE:
      new_val = int(str(val).replace(str(target[0]), str(target[1])))
    case Op.OCTAL:
      new_val = decToOctal(val)
    case Op.BACKSPACE:
      new_val = int(str(val)[:-1] or 0)

  return new_val if len(str(new_val)) <= 4 else val

def get_display_value(instructions: str):
  disp = 0
  for button in parse_buttons(instructions):
    disp = do_op(disp, button[0], button[1])
  return disp

def p1(instructions: str):
  display_values = set()

  for combs in itertools.product(instructions.split(' '), repeat=3):
    display_values.add(get_display_value(''.join(combs)))

  return sum(display_values)

def p2(instructions: str):
  buttons = parse_buttons(instructions)
  display_values = set([0])
  queue = deque(display_values)
  while len(queue):

    disp = queue.pop()
    for button in buttons:
      new_disp = do_op(disp, button[0], button[1])
      if new_disp not in display_values:
        queue.append(new_disp)
        display_values.add(new_disp)

  return sum(display_values)

if __name__ == "__main__":
  instructions = get_file("./package/inputs/day5.txt")
  print(p1(instructions))
  print(p2(instructions))
