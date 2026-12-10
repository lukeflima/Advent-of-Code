import sys
from collections import deque

from z3 import BoolVector, Or, Solver, sat


def get_print_time(mainboard: list[list[str]]) -> int:
    total_time = 0
    print_time = { '|': 2, '-': 3, 'F': 5,'7': 7,'L': 11, 'J': 13 }
    for y in range(len(mainboard)):
        for x in range(len(mainboard[0])):
            c = mainboard[y][x]
            if c in print_time:
                factor = y + 1 + x*1000
                total_time += factor* print_time[c]
    return total_time

def in_grid(p: tuple[int, int], w: int, h: int) -> bool:
    return p[0] >= 0 and p[0] < w and p[1] >= 0 and p[1] < h

def tuple_add(p1: tuple[int, int], p2: tuple[int, int]) -> tuple[int, int]:
    return p1[0] + p2[0], p1[1] + p2[1] 

def print_mainboard(mainboard, original_mainboard): 
    for y in range(len(mainboard)):
        for x in range(len(mainboard[0])):
            c = mainboard[y][x]
            co = original_mainboard[y][x]
            if c == co: print(c, end='')
            else: print(f"\033[92m{c}\033[0m", end='')
        print()

def place_components(mainboard: list[list[str]]):
    w, h = len(mainboard[0]), len(mainboard)
    prev_print_time = 0
    while True:
        cur_print_time = get_print_time(mainboard)
        if prev_print_time == cur_print_time: break
        prev_print_time = cur_print_time

        for y in range(h):
            for x in range(w):
                c = mainboard[y][x]
                if c != '.': continue
                p = x, y
                nbors_dir = [(1, 0), (0, 1), (-1, 0), (0, -1)]
                nbors_index = [tuple_add(p, ndir) for ndir in nbors_dir]
                nbors_in_grid = [in_grid(nbor, w, h) for nbor in nbors_index]
                nbors = [mainboard[idx[1]][idx[0]] if in_grid else None for idx, in_grid in zip(nbors_index, nbors_in_grid)]

                def is_not_obstruction_from(p_dir: tuple[int, int]) -> bool:
                    match p_dir:
                        case ( 1,  0): return nbors[0] not in '#LF' if nbors[0] is not None else False
                        case ( 0,  1): return nbors[1] not in '#F7' if nbors[1] is not None else False
                        case (-1,  0): return nbors[2] not in '#J7' if nbors[2] is not None else False
                        case ( 0, -1): return nbors[3] not in '#JL' if nbors[3] is not None else False
                        case _: return False

                nbors_not_obstruction = [is_not_obstruction_from(p_dir) for p_dir in nbors_dir]
                
                if sum(nbors_not_obstruction) == 2:
                    match nbors_not_obstruction:
                        case [True, True, False, False]: mainboard[y][x] = 'F'; continue
                        case [True, False, False, True]: mainboard[y][x] = 'L'; continue
                        case [False, True, True, False]: mainboard[y][x] = '7'; continue
                        case [False, False, True, True]: mainboard[y][x] = 'J'; continue
                        case _: pass
                
                def is_pointing_from(p_dir: tuple[int, int]) -> bool:
                    match p_dir:
                        case ( 1,  0): return nbors[0] in '-7J' if nbors[0] is not None else False
                        case ( 0,  1): return nbors[1] in '|LJ' if nbors[1] is not None else False
                        case (-1,  0): return nbors[2] in '-LF' if nbors[2] is not None else False
                        case ( 0, -1): return nbors[3] in '|7F' if nbors[3] is not None else False
                        case _: return False

                nbors_pointing_at_me = [is_pointing_from(p_dir) for p_dir in nbors_dir]
                num_pointing_at_me = sum(nbors_pointing_at_me)
                nbors_damaged = [nbor == '.' for nbor in nbors]
                if num_pointing_at_me == 2:
                    match nbors_pointing_at_me:
                        case [True, True, False, False]: mainboard[y][x] = 'F'; continue
                        case [True, False, True, False]: mainboard[y][x] = '-'; continue
                        case [True, False, False, True]: mainboard[y][x] = 'L'; continue
                        case [False, True, True, False]: mainboard[y][x] = '7'; continue
                        case [False, True, False, True]: mainboard[y][x] = '|'; continue
                        case [False, False, True, True]: mainboard[y][x] = 'J'; continue
                        case _: pass
                elif num_pointing_at_me == 1 and sum(nbors_damaged) == 1:
                        match nbors_pointing_at_me.index(True), nbors_damaged.index(True):
                            case 0, 1: mainboard[y][x] = 'F'; continue
                            case 0, 2: mainboard[y][x] = '-'; continue
                            case 0, 3: mainboard[y][x] = 'L'; continue
                            case 1, 0: mainboard[y][x] = 'F'; continue
                            case 1, 2: mainboard[y][x] = '7'; continue
                            case 1, 3: mainboard[y][x] = '|'; continue
                            case 2, 0: mainboard[y][x] = '-'; continue
                            case 2, 1: mainboard[y][x] = '7'; continue
                            case 2, 3: mainboard[y][x] = 'J'; continue
                            case 3, 0: mainboard[y][x] = 'L'; continue
                            case 3, 1: mainboard[y][x] = '|'; continue
                            case 3, 2: mainboard[y][x] = 'J'; continue
                elif num_pointing_at_me == 0 and sum(nbors_damaged) == 2:
                    match nbors_damaged:
                        case [True, True, False, False]: mainboard[y][x] = 'F'; continue
                        case [True, False, True, False]: mainboard[y][x] = '-'; continue
                        case [True, False, False, True]: mainboard[y][x] = 'L'; continue
                        case [False, True, True, False]: mainboard[y][x] = '7'; continue
                        case [False, True, False, True]: mainboard[y][x] = '|'; continue
                        case [False, False, True, True]: mainboard[y][x] = 'J'; continue



def part1(input_str: str) -> int:
    mainboard = [list(line) for line in input_str.splitlines()]
    place_components(mainboard)
   # print_mainboard(mainboard, [list(line) for line in input_str.splitlines()])
    return get_print_time(mainboard)

def part2(input_str: str) -> int:
    mainboard = [list(line) for line in input_str.splitlines()]
    place_components(mainboard)
    w, h = len(mainboard[0]), len(mainboard)
    
    def get_paths(mainboard):
        visited = set()
        paths = []
        for y in range(h):
            for x in range(w):
                if (x, y) in visited or mainboard[y][x] in '.#':
                    continue
                q = deque([(x,y)])
                path = set()
                while q:
                    cur = q.popleft()
                    if cur in path: continue
                    if mainboard[y][x] not in "#.":
                        path.add(cur)

                    match mainboard[cur[1]][cur[0]]:
                        case '7':
                            np = tuple_add(cur, (-1, 0))
                            q.append(np)
                            np = tuple_add(cur, (0, 1))
                            q.append(np)
                        case 'F': 
                            np = tuple_add(cur, (1, 0))
                            q.append(np)
                            np = tuple_add(cur, (0, 1))
                            q.append(np)
                        case '-': 
                            np = tuple_add(cur, (-1, 0))
                            q.append(np)
                            np = tuple_add(cur, (1, 0))
                            q.append(np)
                        case '|': 
                            np = tuple_add(cur, (0, -1))
                            q.append(np)
                            np = tuple_add(cur, (0, 1))
                            q.append(np)
                        case 'L': 
                            np = tuple_add(cur, (1, 0))
                            q.append(np)
                            np = tuple_add(cur, (0, -1))
                            q.append(np)
                        case 'J': 
                            np = tuple_add(cur, (-1, 0))
                            q.append(np)
                            np = tuple_add(cur, (0, -1))
                            q.append(np)
                visited |= path
                paths.append(path)

        return paths

    damaged_var = {}
    for y in range(h):
        for x in range(w):
            if mainboard[y][x] != '#':
                damaged_var[(x, y)] = BoolVector(f"{x},{y}", 4)
    
    s = Solver()

    for damaged, var in damaged_var.items():
        # [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        c = mainboard[damaged[1]][damaged[0]]
        match c:
            case '7': s.add(var[2] == True); s.add(var[1] == True)
            case 'F': s.add(var[0] == True); s.add(var[1] == True)
            case 'J': s.add(var[2] == True); s.add(var[3] == True)
            case 'L': s.add(var[0] == True); s.add(var[3] == True)
            case '-': s.add(var[0] == True); s.add(var[2] == True)
            case '|': s.add(var[1] == True); s.add(var[3] == True)
 
        n_dir = (1, 0) #right
        np = tuple_add(damaged, n_dir)
        if not in_grid(np, w, h): 
            s.add(var[0] == False)
        else:
            nc = mainboard[np[1]][np[0]]
            if nc in "#|LF": s.add(var[0] == False)
            elif nc != '.': s.add(var[0] == True)
            if nc != "#": s.add(var[0] == damaged_var[np][2])

        
        n_dir = (0, 1) #down
        np = tuple_add(damaged, n_dir)
        if not in_grid(np, w, h): 
            s.add(var[1] == False)
        else:
            nc = mainboard[np[1]][np[0]]
            if nc in "#-7F": s.add(var[1] == False)
            elif nc != '.': s.add(var[1] == True) 
            if nc != "#": s.add(var[1] == damaged_var[np][3])

        n_dir = (-1, 0) #left
        np = tuple_add(damaged, n_dir)
        if not in_grid(np, w, h): 
            s.add(var[2] == False)
        else:
            nc = mainboard[np[1]][np[0]]
            if nc in "#|J7": s.add(var[2] == False)
            elif nc != '.': s.add(var[2] == True) 
            if nc != "#": s.add(var[2] == damaged_var[np][0])

        n_dir = (0, -1) #top
        np = tuple_add(damaged, n_dir)
        if not in_grid(np, w, h): 
            s.add(var[3] == False)
        else:
            nc = mainboard[np[1]][np[0]]
            if nc in "#-JL": s.add(var[3] == False)
            elif nc != '.': s.add(var[3] == True) 
            if nc != "#": s.add(var[3] == damaged_var[np][1])

        s.add(sum(var) == 2)
    
    while s.check() == sat:
        sol = s.model()
        for (x, y), var in damaged_var.items():
            right, bottom, left, top = bool(sol[var[0]]), bool(sol[var[1]]), bool(sol[var[2]]), bool(sol[var[3]])
            match right, bottom, left, top : 
                case True, True, False, False: mainboard[y][x] = 'F'      
                case True, False, True, False: mainboard[y][x] = '-'      
                case True, False, False, True: mainboard[y][x] = 'L'      
                case False, True, True, False: mainboard[y][x] = '7'      
                case False, True, False, True: mainboard[y][x] = '|'      
                case False, False, True, True: mainboard[y][x] = 'J'
                case _: print("wtf"); return 0
        
        paths = get_paths(mainboard)
        for path in paths:
            block = []
            for p in path:
                for i in range(4):
                    var = damaged_var[p]
                    block.append(var[i] != sol[var[i]])
            s.add(Or(*block))
        print(len(paths))
        if len(paths) == 1:
            break
    
  #  colors = list(range(31, 38)) + list(range(91, 98))
  #  print()
  #  paths = get_paths(mainboard)
  #  for y in range(h):
  #      for x in range(w):
  #          c = mainboard[y][x] 
  #          if c in '.#': print(c, end='')
  #          else:
  #              p = (x, y)
  #              for i, path in enumerate(paths):
  #                  if p in path:
  #                      print(f"\033[{colors[i%len(colors)]}m{c}\033[0m", end='')
  #                      break
  #      print()


    return get_print_time(mainboard)

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
