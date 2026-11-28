import sys


def part1(input: str) -> str:
    return ""

def part2(input: str) -> str:
    return ""

def main():
    if len(sys.argv) != 2: print("Usage: main.py input.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input = infile.read()
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))

if __name__ == "__main__":
    main()
