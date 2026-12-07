import sys
from collections import defaultdict, deque


def find_path(src: str, dst: str, graph: dict[str, set[str]]) -> list[str]:
    q = deque([(src, '')])
    dp = {}
    while q:
        cur, prev = q.popleft()
        if cur in dp: continue
        dp[cur] = prev
        if cur == dst:
            break
        for w in graph[cur]:
            q.append((w, cur))
    path = [dst]
    cur = dst
    while cur != src:
        prev = dp[cur]
        path.append(prev)
        cur = prev
    return path[::-1]


def get_populated_grid(input_str: str) -> tuple[list[list[str]], int]:
    graph = defaultdict(set)
    for line in input_str.splitlines():
        [n, wires_str] = line.split('-')
        wires = set(wires_str.split(','))
        graph[n] |= wires
        for w in wires:
            graph[w].add(n)

    grid_size = int(len(graph)**0.5)
    corners_lights = [n for n in graph if len(graph[n]) == 2]
    
    grid = [['' for _ in range(grid_size)] for _ in range(grid_size)]
   
    c1 = corners_lights[0]
    corner_placed = False
    not_placed = ''
    for i in range(3):
        c2 = corners_lights[i + 1]
        path = find_path(c1, c2, graph)
        if len(path) == grid_size:
            if corner_placed:
               for i in range(grid_size):
                    grid[i][0] = path[i]
            else: 
                for i in range(grid_size):
                    grid[0][i] = path[i]
                corner_placed = True
        else:
            not_placed = c2

    path = find_path(grid[0][grid_size - 1], not_placed, graph)
    for i in range(grid_size):
        grid[i][grid_size - 1] = path[i]

    path = find_path(grid[grid_size - 1][0], not_placed, graph)
    for i in range(grid_size):
        grid[grid_size - 1][i] = path[i]
    
    for i in range(1, grid_size - 1):
        path = find_path(grid[i][0], grid[i][grid_size - 1], graph)
        for j in range(grid_size):
            grid[i][j] = path[j]

    return grid, grid_size

def part1(input_str: str) -> str:
    grid, grid_size = get_populated_grid(input_str)
    return grid[grid_size//2][grid_size//2]

def part2(input_str: str) -> str:
    grid, grid_size = get_populated_grid(input_str)
    
    grid_to_pos = {grid[i][j]: (i, j) for i in range(grid_size) for j in range(grid_size)}
    actual_grid_pos = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    def diff_tuple(p1: tuple[int, int], p2: tuple[int, int]) -> tuple[int, int]:
        return (p1[0] - p2[0], p1[1] - p2[1])

    diff1_2 = diff_tuple(grid_to_pos['1'], grid_to_pos['2'])
    adiff1_2 = diff_tuple(actual_grid_pos['1'], actual_grid_pos['2'])

    def flipxy(p: tuple[int, int], flip: bool) -> tuple[int, int]:
        if flip: return p[1], p[0]
        return p
    
    def negate(p: tuple[int, int], negate_x: bool, negate_y: bool) -> tuple[int, int]: 
        def _neg(x: int, negate) -> int: 
            return -x if negate else x

        return _neg(p[0], negate_x), _neg(p[1], negate_y)

    flip = abs(diff1_2[0]) == abs(adiff1_2[1]) and abs(diff1_2[1]) == abs(adiff1_2[0])
    diff1_2 = flipxy(diff1_2, flip)
    
    negate_x = diff1_2[0] == -adiff1_2[0]
    negate_y = diff1_2[1] == -adiff1_2[1]
    diff1_2 = negate(diff1_2, negate_x, negate_y)
    
    assert diff1_2 == adiff1_2
    
    diff1_2026 = diff_tuple(grid_to_pos['1'], grid_to_pos['2026'])
    diff1_2026 = negate(flipxy(diff1_2026, flip), negate_x, negate_y)
    actual_grid_pos['2026'] = diff_tuple(actual_grid_pos['1'], diff1_2026)

    return ','.join(map(str, actual_grid_pos['2026']))

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
