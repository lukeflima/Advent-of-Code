import sys
from math import ceil, sqrt


def part1(input_str: str) -> str:
    lines = input_str.splitlines()
    [_, seed] = lines[0].split(": ")
    [_, start] = lines[1].split(": "); start = int(start)
    [_, length] = lines[2].split(": "); length = int(length)

    step = 1
    while len(seed) < start + length:
        s = step - 1
        e = s + step 
        appendage = seed[s:e]
        seed += appendage[::-1]
        step += 1

    return seed[start-1:start+length-1]

def part2(input_str: str) -> str:
    lines = input_str.splitlines()
    [_, seed] = lines[0].split(": ")
    [_, start] = lines[1].split(": "); start = int(start) + 100000000000000
    [_, length] = lines[2].split(": "); length = int(length)

    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
    #    ^     ^                   ^
    #    4    10                  30

    #    30 - len(seed) = 25
    # n**2 + n = 50 => n = 6.5 -ceil-> 7
    # (6**2 + 6)/2= 21 + len(seed) = 26
    # 7 + (7 - (30 - 26)) = 11

    #   10 - len(seed) = 5
    # n**2 + n = 10 => n = 2.7 -ceil-> 3
    # (2**2 + 2) / 2 = 3 + len(seed) = 8
    # 3 + (3 - (10 - 8))  = 4

    #   4 <= len(seed) -> seed[4 - 1] == 'd'

    def resolve_position(pos: int) -> str:
        if pos <= len(seed): return seed[pos-1]

        # (n*(n+1)) // 2 = (pos - seed_len)
        c = -2*(pos - len(seed))
        x = (-1 + sqrt(1 - 4*c))/2
        n = ceil(x)

        first_pos = ((n - 1)**2 + n-1)//2 + len(seed)
        seq_pos = pos - first_pos
        src_pos = n + (n - seq_pos)  
        return resolve_position(src_pos)

    password = ""
    for i in range(start, start+length):
       password += resolve_position(i)

    return password

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
