import sys
from collections import defaultdict

type Point = tuple[int, int]
type Trees = set[Point]
type CoordDict = dict[int, Trees]

def parse_trees(input_str: str) -> tuple[Trees, CoordDict, CoordDict]:
        trees = set()
        xs = defaultdict(set)
        ys = defaultdict(set)
        lines = input_str.strip().splitlines()
        for j, line in enumerate(lines):
            for i, c in enumerate(line.strip()):
                if c == '#':  
                    p = (i, j)
                    trees.add(p)
                    xs[i].add(p)
                    ys[j].add(p)
        
        return trees, xs, ys 

def part1(trees: Trees, xs: CoordDict, ys: CoordDict) -> int:
    squares = 0
    squares_count = defaultdict(int)
    for x, y in trees:
        squares_count.clear()

        for xi, yi in xs[x] | ys[y]:
            if xi < x or yi < y: continue
            if x == xi and y == yi: continue

            square_index = yi - y if xi == x else xi - x
            squares_count[square_index] += 1
            if squares_count[square_index] == 2:
                diag_point = (x + square_index, y + square_index)
                if diag_point in trees:
                    squares += 1
   
    return squares

def part2(trees: Trees, xs: CoordDict, ys: CoordDict) -> int:
    squares = 0
    squares_count = defaultdict(int)
    for x, y in trees:
        squares_count.clear()

        for xi, yi in trees:
            if yi <= y: continue

            diff = (xi - x, yi - y)
            square_index = diff if diff[0] >= 0 else (diff[1], -diff[0])
            squares_count[square_index] += 1

        for sci in squares_count:
            if squares_count[sci] == 2:
                diag_point = (x + sci[0] - sci[1], y + sci[1] + sci[0])
                if diag_point in trees:
                    squares += 1
    
    squares += part1(trees, xs, ys) 
    return squares

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    trees, xs, ys = parse_trees(input_str)
    print("Part 1:", part1(trees, xs, ys))
    print("Part 2:", part2(trees, xs, ys))

if __name__ == "__main__":
    main()
