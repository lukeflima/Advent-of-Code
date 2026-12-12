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
    
    def get_can_go_to_grid(grid: list[list[str]]):
        q = deque([])
        for a in range(len(grid)):
            if grid[a][0] == ".":
                q.append(((0, a), "left" ,0))
            if grid[a][len(grid[0])-1]== ".":
                q.append(((len(grid[0])-1, a), "right", 0))
            if grid[0][a] == ".":
                q.append(((a, 0), "top", 0))
            if grid[len(grid)-1][a] == ".":
                q.append(((a, len(grid)-1), "bot", 0))
        visited = set()

        res = []
        while q:
            cur, src, dist = q.popleft()
            if (cur, src) in visited: continue
            visited.add((cur, src))
            x, y = cur
            if x == 0:
                res.append((src, "left", dist))
            if x == len(grid[0]) - 1:
                res.append((src, "right", dist))
            if y == 0:
                res.append((src, "top", dist))
            if y == len(grid) - 1:
                res.append((src, "bot", dist))
            for (dx, dy) in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid) and grid[ny][nx] == '.':
                    q.append(((nx, ny), src, dist + 1))
        can_go_to = defaultdict(dict)
        for src, dst, dist in res:
            if src == dst: continue
            can_go_to[src][dst] = dist
        return can_go_to

    def get_can_go_to_plan(plan: list[list[str]], room_can_go_to):
        q = deque([])
        for a in range(len(plan)):
            if "left" in room_can_go_to[plan[a][0]]:
                q.append(((0, a), "right", "left", 0))
            if "right" in room_can_go_to[plan[a][len(plan[0])-1]]:
                q.append(((len(plan[0])-1, a), "left", "right", 0))
            if "top" in room_can_go_to[plan[0][a]]:
                q.append(((a, 0), "bot", "top", 0))
            if "bot" in room_can_go_to[plan[len(plan)-1][a]]:
                q.append(((a, len(plan)-1), "top", "bot", 0))

        visited = {}
        
        name_to_dir = {"right": (1, 0), "left": (-1, 0), "top": (0, -1), "bot": (0, 1)}
        prev_to_cur = {"right": "left", "left": "right", "top": "bot", "bot": "top"} 
        res = []
        while q:
            cur, prev, src, dist = q.popleft()
            if (cur, prev, src) in visited and dist >= visited[(cur, prev, src)]: continue
            visited[(cur, prev, src)] = dist
            x, y = cur
            cur_room = plan[y][x]
            if x == 0:
                for dst, d in room_can_go_to[cur_room][prev_to_cur[prev]].items():
                    res.append((src, dst, dist + d))
            if x == len(plan[0]) - 1:
                for dst, d in room_can_go_to[cur_room][prev_to_cur[prev]].items():
                    res.append((src, dst, dist + d))
            if y == 0:
                for dst, d in room_can_go_to[cur_room][prev_to_cur[prev]].items():
                    res.append((src, dst, dist + d))
            if y == len(plan) - 1:
                for dst, d in room_can_go_to[cur_room][prev_to_cur[prev]].items():
                    res.append((src, dst, dist + d))
            for dstr, d in room_can_go_to[cur_room][prev_to_cur[prev]].items():
                dx, dy = name_to_dir[dstr]
                nx, ny = x + dx, y + dy
                if 0 <= nx < len(plan[0]) and 0 <= ny < len(plan):
                    room = plan[ny][nx]
                    if prev_to_cur[dstr] not in room_can_go_to[room]: continue
                    q.append(((nx, ny), dstr, src, dist + d))

        can_go_to = {}
        for src, dst, dist in res:
            if src == dst: continue
            if src not in can_go_to: can_go_to[src] = {}
            if dst not in can_go_to[src]: can_go_to[src][dst] = float('inf')
            can_go_to[src][dst] = min(can_go_to[src][dst], dist)
        return dict(can_go_to)
    
    unsolvables = set()
    room_can_go_to = defaultdict(dict)
    for room, (plan, grid) in rooms.items():
        can_go_to = get_can_go_to_grid(grid)
        print(can_go_to)
        room_can_go_to[room] = can_go_to
    
    for room, (plan, grid) in rooms.items():
        print(get_can_go_to_plan(plan, room_can_go_to))

    (plan_t, _) = rooms['T']
    for row in plan_t:
        if any(r in unsolvables for r in row):
            print(row)
    return ""

def part2(input_str: str) -> str:
    return ""

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
