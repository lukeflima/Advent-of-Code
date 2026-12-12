import sys


def parse_instructions(input_str: str):
    instructions = []
    for line in input_str.splitlines():
        words = line.split()
        instruction = []
        match words[:5]:
            case ["acc", "=", "acc", "+", n]: instruction = ["add", int(n), None]
            case ["acc", "=", n, "-", "acc"]: instruction = ["sub", int(n), None]
        if len(words) > 5:
            cond = words[5:]
            instruction[-1] = (cond[2], int(cond[3]))
        instructions.append(instruction)

    return instructions

def part1(input_str: str) -> int:
    instructions = parse_instructions(input_str) 

    acc = 2026
    for [op, num, cond] in instructions:
        execute = True
        if cond:
            [ls_or_gt, n] = cond
            if ls_or_gt == '<':
                execute = acc < n
            if ls_or_gt == '>':
                execute = acc > n
        if execute:
            if op == "add":
                acc = acc + num
            if op == "sub":
                acc = num - acc

    return acc

def part2(input_str: str) -> int:
    instructions = parse_instructions(input_str) 
    possible_values = {(2026, 2026)}

    def apply(interval, op, num):
        s, e = interval
        if op == "add":
            return (s - num, e - num)
        if op == "sub":
            s = num - s
            e = num - e
            return (min(s, e), max(s, e))
        assert False
    
    def add_if_valid(values, interval):
            s, e = interval
            if s <= e:
                values.add(interval)
    
    for [op, num, cond] in instructions[::-1]:
        new_values = set()
        for (s, e) in possible_values:
            ns, ne = apply((s, e), op, num)
            if cond:
                [ls_or_gt, n] = cond
                if ls_or_gt == '<':
                    add_if_valid(new_values, (max(n, s), e))
                    add_if_valid(new_values, (ns, min(n-1, ne)))
                if ls_or_gt == '>':
                    add_if_valid(new_values, (s, min(n, e)))
                    add_if_valid(new_values, (max(ns, n+1), ne))
            else:
                add_if_valid(new_values, (ns, ne))

        new_values = sorted(new_values)
        possible_values = []
        i = 0
        while i < len(new_values):
            s1, e1 = new_values[i]
            while i + 1 < len(new_values):
                s2, e2 = new_values[i + 1]
                if e1 + 1 == s2:
                    e1 = e2
                elif s1 <= s2 <= e1:
                    e1 = max(e1, e2)
                else: 
                    break
                i += 1

            possible_values.append((s1, e1))
            i += 1

    res = 0
    for (s, e) in possible_values:
        res += e - s + 1

    return res


def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
