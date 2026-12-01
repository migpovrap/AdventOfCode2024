def dial(rotations):
    pos = 50
    for r in rotations:
        pos = (pos + r) % 100
        yield pos

def parse1(inp):
    for line in inp.splitlines():
        if not line:
            continue
        d = 1 if line[0] == "R" else -1
        a = int(line[1:])
        yield a * d

def parse2(inp):
    for line in inp.splitlines():
        if not line:
            continue
        d = 1 if line[0] == "R" else -1
        a = int(line[1:])
        for _ in range(a):
            yield d

def part_one(inp):
    return sum(1 for x in dial(parse1(inp)) if x == 0)

def part_two(inp):
    return sum(1 for x in dial(parse2(inp)) if x == 0)

if __name__ == "__main__":
    import sys
    data = sys.stdin.read()
    print(part_one(data))
    print(part_two(data))