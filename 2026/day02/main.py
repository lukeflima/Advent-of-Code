import sys
from collections import Counter

ways = "roygbv"
graph = {}
for i, c1 in enumerate(ways):
    graph[c1] = {}
    for j in range(len(ways)):
        graph[c1][ways[(i + j + 1)%6]] = j + 1 

def part1(input_str: str) -> int:   
    distance = 0
    cur = 'r'
    for c in input_str.strip():
        distance += graph[cur][c]
        cur = c
    return distance

def part2(input_str: str) -> int:
    freqs = Counter(input_str.strip())
    distance = 0
    cur = 'r'
    while True:
        distance += freqs[cur]*6
        del freqs[cur]
        
        if len(freqs) == 0: break

        farthest = max(freqs, key=lambda c: graph[cur][c])
        distance += graph[cur][farthest]        
        freqs[farthest] -= 1
        cur = farthest
    return distance

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
