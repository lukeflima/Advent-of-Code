import sys


def part1(input_str: str) -> int:
    res = 0
    for barcode in input_str.splitlines():
        pattern = []
        for pattern_size in range(1, len(barcode) + 1):
            pattern = ['?']*pattern_size
            for i, c in enumerate(barcode):
                if c == '?': continue

                if pattern[i % pattern_size] == '?':
                    pattern[i % pattern_size] = c
                elif pattern[i % pattern_size] != c:
                    break
            else:
                break

        res += len(pattern)

    return res

def part2(input_str: str) -> int:
    barcode = input_str.replace('\n', '')
    
    pattern = []
    for pattern_size in range(1, len(barcode) + 1):
        pattern = ['?']*pattern_size
        for i, c in enumerate(barcode):
            if c == '?': continue

            if pattern[i % pattern_size] == '?': 
                pattern[i % pattern_size] = c
            elif pattern[i % pattern_size] != c: 
                break
        else: 
            break

    return len(pattern)

def main():
    if len(sys.argv) != 2: print("Usage: main.py input_str.txt"); sys.exit(1)
    with open(sys.argv[1]) as infile: input_str = infile.read()
    print("Part 1:", part1(input_str))
    print("Part 2:", part2(input_str))

if __name__ == "__main__":
    main()
