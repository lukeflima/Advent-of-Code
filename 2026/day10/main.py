import sys
from collections import defaultdict, deque
from heapq import heappop, heappush
from math import inf


def tuple_add[T: (int, float, str)](p1: tuple[T, T], p2: tuple[T, T]) -> tuple[T, T]:
    return p1[0] + p2[0], p1[1] + p2[1]

def part1(input_str: str) -> int:
    grids = [i.splitlines() for i in input_str.split("\n\n")]
    res: int = 1
    for grid in grids:
        w, h = len(grid[0]), len(grid)
        robots: set[tuple[int, int]] = set()
        safe_spots: set[tuple[int, int]] = set()
        for y in range(h):
            for x in range(w):
                c = grid[y][x]
                if c == '@': robots.add((x, y))
                if c == 'S': safe_spots.add((x, y))
        
        total: int = 0
        for robot in robots:
            q = deque([(robot, 0)])
            visited: set[tuple[int, int]] = set()
            while q:
                cur, dist = q.popleft()
                if cur in visited: continue
                visited.add(cur)
                if cur in safe_spots:
                    total += dist
                    break
                for n_dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                    np = tuple_add(cur, n_dir)
                    if grid[np[1]][np[0]] != '#':
                        q.append((np, dist+1))
        res *= total

    return res

def part2(input_str: str) -> int:
    grids = [i.splitlines() for i in input_str.split("\n\n")]
    res: int = 1
    for grid in grids:
        width, height = len(grid[0]), len(grid)
        robots: list[tuple[int, int]] = []
        safe_spots: list[tuple[int, int]] = []
        for y in range(height):
            for x in range(width):
                c = grid[y][x]
                if c == '@': robots.append((x, y))
                if c == 'S': safe_spots.append((x, y))
        
        robot_closest_safe = []
        for robot in robots:
            q = deque([(robot, 0)])
            visited_ = set()
            while q:
                cur, dist = q.popleft()
                if cur in visited_: continue
                visited_.add(cur)
                if cur in safe_spots:
                    robot_closest_safe.append(safe_spots.index(cur))
                    break
                for n_dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                    np = tuple_add(cur, n_dir)
                    if grid[np[1]][np[0]] != '#':
                        q.append((np, dist+1))

        shortest_dist_to_s = []
        for safe in safe_spots:
            q = deque([(safe, 0)])
            visited_ = {}
            while q:
                cur, dist = q.popleft()
                if cur in visited_: continue
                visited_[cur] = dist
                for n_dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                    np = tuple_add(cur, n_dir)
                    if grid[np[1]][np[0]] != '#':
                        q.append((np, dist+1))
            shortest_dist_to_s.append(visited_)

        def h(robots):
            h = max(shortest_dist_to_s[safe_i][r] for r, safe_i in zip(robots, robot_closest_safe)) 
            return h
                
        goal = tuple(safe_spots) 
        q = [(0, 0, tuple(robots))]
        visited = defaultdict(lambda: inf)
        while q:
            cost, dist, rs = heappop(q)
            if dist > visited[rs]: continue
            
            if rs == goal:
                res *= dist
                break
            
            for n_dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                next_rs = []
                for r in rs:
                    nr = tuple_add(r, n_dir)
                    if grid[nr[1]][nr[0]] == '#':
                        next_rs.append(r)
                    else: 
                        next_rs.append(nr)
                ndist = dist + 1
                next_rs = tuple(next_rs)

                if len(set(next_rs)) != len(next_rs): continue 
                if ndist >= visited[next_rs] : continue
                
                visited[next_rs] = ndist
                heappush(q, (ndist + h(next_rs), ndist, next_rs))
 
        
    return res

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
