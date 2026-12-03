import sys
from collections import Counter
from functools import reduce
from operator import mul


def part1(input_str: str) -> int:
    IDs = Counter(int(n) for n in input_str.split())
    return reduce(mul, (ID for ID, _ in IDs.most_common(3))) 

def part2(input_str: str) -> int:
    IDs = Counter(int(n) for n in input_str.split())
    return reduce(mul, (ID for ID, _ in IDs.most_common()[-3:])) 

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
