import heapq
import sys
from collections import defaultdict, deque


def part1(input_str: str) -> str:
    rooms = {}
    for room_str in input_str.split("\n\n\n"):
        [room_name_str, plan_str, grid_str] = room_str.split('\n\n')
        room_name = room_name_str.split()[1][1:-2]
        plan = list(map(list, plan_str.splitlines()))
        grid = list(map(list, grid_str.splitlines()))
        rooms[room_name] = (plan, grid)

    dirs = ["left", "right", "top", "bot"]
    name_to_dir = {"right": (1, 0), "left": (-1, 0), "top": (0, -1), "bot": (0, 1)}
    dirs_opposite = {"right": "left", "left": "right", "top": "bot", "bot": "top"}
    
    def border_cells(n: int, side: str):
        if side == "left":  return [(0, i) for i in range(n)]
        if side == "right": return [(n - 1, i) for i in range(n)]
        if side == "top":   return [(i, 0) for i in range(n)]
        if side == "bot":   return [(i, n - 1) for i in range(n)]
        assert False

    def get_can_go_to_grid(grid: list[list[str]]):
        n = len(grid)
        can_go_to = defaultdict(dict)
        for src in dirs:
            q = deque([])
            for (x, y) in border_cells(n, src):
                if grid[y][x] == ".":
                    q.append((x, y))

            dist = defaultdict(int)
            while q:
                x, y = q.popleft()
                for dx, dy in name_to_dir.values():
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < n and grid[ny][nx] == "." and (nx, ny) not in dist:
                        dist[(nx, ny)] = dist[(x, y)] + 1
                        q.append((nx, ny))
            
            for dst in dirs:
                if dst == src: continue
                ds = [dist[c] for c in border_cells(n, dst) if c in dist]
                if ds: can_go_to[src][dst] = min(ds)

        return can_go_to

    def get_can_go_to_plan(plan: list[list[str]], room_can_go_to):
        n = len(plan)
        can_go_to = defaultdict(dict)
        for src in dirs:
            q = []
            for p in border_cells(n, src):
                q.append((0, p, src))
            heapq.heapify(q)

            dist = defaultdict(lambda: float('inf'))
            while q:
                d, cur, side = heapq.heappop(q)
                x, y = cur
                if d > dist[(cur, side)]: continue
                
                for dst, w in room_can_go_to[plan[y][x]][side].items():
                    if d + w < dist[(cur, dst)]:
                        dist[(cur, dst)] = d + w
                        heapq.heappush(q, (d + w, cur, dst))
                
                dx, dy = name_to_dir[side]
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < n:
                    np = nx, ny
                    ns = dirs_opposite[side]
                    if d + 1 < dist[(np, ns)]:
                        dist[(np, ns)] = d + 1
                        heapq.heappush(q, (d + 1, np, ns))

            for dst in dirs:
                if dst == src: continue

                ds = []
                for p in border_cells(n, dst):
                    if (p, dst) in dist:
                        ds.append(dist[p, dst])

                if len(ds) > 0: 
                    can_go_to[src][dst] = min(ds)
        
        return can_go_to

    room_can_go_to = {room: get_can_go_to_grid(grid) for room, (plan, grid) in rooms.items()}
    for _ in range(8 + 1):
        next_room_can_go = {}
        for room, (plan, _) in rooms.items():
            next_room_can_go[room] = get_can_go_to_plan(plan, room_can_go_to) 

        room_can_go_to = next_room_can_go

    return str(room_can_go_to['T']['left']['right'])

def part2(input_str: str) -> str:
    return "*"

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
