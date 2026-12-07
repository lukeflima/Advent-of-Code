import sys
from collections import defaultdict

from z3 import Real, Solver, sat


def part1(input_str: str) -> str:
    locations: dict[str, str] = {}
    for locations_str in input_str.splitlines():
        [location, instruction] = locations_str.split(" ", 1)
        locations[location] = instruction
   
    locations_resolved: dict[str, tuple[int, int]] = {}
    def resolve(location: str) -> tuple[int, int]:
        if location in locations_resolved:
            return locations_resolved[location]

        instruction = locations[location]
        if instruction.startswith("is at"):
            [x, y] = instruction[6:].split(',')
            locations_resolved[location] = int(x), int(y)
        elif instruction.startswith("is between"):
            [l1, l2] = instruction[11:].split(" and ")
            location1 = resolve(l1)
            location2 = resolve(l2)
            locations_resolved[location] = (location1[0] + location2[0])//2, (location1[1] + location2[1])//2
        else:
            [_, delta, _, l1] = instruction.split()
            [dx, dy] = map(int, delta.split(","))
            location1 = resolve(l1)
            locations_resolved[location] = location1[0] + dx, location1[1] + dy

        return locations_resolved[location]

    return ','.join(map(str, resolve("SHOVEL")))


def part2(input_str: str) -> str:
    locations: dict[str, set[str]] = defaultdict(set)
    for locations_str in input_str.splitlines():
        [location, instruction] = locations_str.split(" ", 1)
        locations[location].add(instruction)

    all_locations: set[str] = set(locations.keys())
    for location, instructions in locations.items():
        for instruction in instructions: 
            if instruction.startswith("is at"):
                continue
            elif instruction.startswith("is between"):
                [l1, l2] = instruction[11:].split(" and ")
                all_locations.add(l1)
                all_locations.add(l2)
            else:
                [_, delta, _, l1] = instruction.split()
                all_locations.add(l1)

    solver = Solver()
    lis = {l: (Real(f"{l}x"), Real(f"{l}y")) for l in all_locations}
        
    for location, instructions in locations.items():
        li = lis[location]
        for instruction in instructions:
            if instruction.startswith("is at"):
                [x, y] = instruction[6:].split(',')
                solver.add(li[0] == x)
                solver.add(li[1] == y)
            elif instruction.startswith("is between"):
                [l1, l2] = instruction[11:].split(" and ")
                l1i, l2i = lis[l1], lis[l2]
                solver.add(2*li[0] == l1i[0] + l2i[0])
                solver.add(2*li[1] == l1i[1] + l2i[1])
            else:
                [_, delta, _, l1] = instruction.split()
                l1i = lis[l1]
                [dx, dy] = map(int, delta.split(","))
                solver.add(li[0] == l1i[0] + dx)
                solver.add(li[1] == l1i[1] + dy)
    
    assert solver.check() == sat
    sol = solver.model()
    xi = lis['X']
    return f"{sol[xi[0]]},{sol[xi[1]]}"

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()

#D  =  (11964, 12022)
#DV  =  (11863, 12289)
#V  =  (12194, 12009)
