import sys
from dataclasses import dataclass


@dataclass 
class Append: num: int
@dataclass
class Multiply: num: int
@dataclass
class Divide: num: int
@dataclass
class Replace: num: str; by: str
@dataclass
class Octal: pass
@dataclass
class Backspace: pass

type Button = Append | Multiply | Divide | Replace | Octal | Backspace

def parse_button(button_str: str) -> Button:
    button_str = button_str[1:-1]
    if len(button_str) == 1: return Append(int(button_str))
    if button_str == 'oct':  return Octal()
    if button_str == 'bksp': return Backspace()
    if button_str[0] == '*': return Multiply(int(button_str[1:]))
    if button_str[0] == '/': return Divide(int(button_str[1:]))
    return Replace(*button_str.split("->"))


def exec_button(display: int, button: Button) -> int:
    res = 0
    match button:
        case Append(num): res = display*10 + num
        case Multiply(num): res = display * num
        case Divide(num): res = display // num
        case Replace(num, by): res = int(str(display).replace(num, by))
        case Octal(): res = int(f"{display:o}")
        case Backspace(): res = display//10

    return res if res <= 9999 else display

def part1(input_str: str) -> int:
    buttons = [parse_button(button_str) for button_str in input_str.split()]
   
    values = {0}
    for button1 in buttons:
        display1 = exec_button(0, button1)
        values.add(display1)
        for button2 in buttons:
            display2 = exec_button(display1, button2)
            values.add(display2)
            for button3 in buttons:
                display3 = exec_button(display2, button3)
                values.add(display3)

    return sum(values)

def part2(input_str: str) -> int:
    buttons = [parse_button(button_str) for button_str in input_str.split()]
    
    values = {0}
    prev_values = values
    while True:
        cur_values = set()
        for button in buttons:
            for value in prev_values:
                v = exec_button(value, button)
                if v not in values:
                    cur_values.add(v)
        
        if len(cur_values) == 0: break

        values |= cur_values
        prev_values = cur_values
        
    return sum(values)

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
