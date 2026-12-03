def handle_part_1(lines: list[str]) -> int:
    return len(polymerization(lines[0]))


def handle_part_2(lines: list[str]) -> int:
    initial = lines[0]

    min_polymer = -1
    for letter in list('abcdefghijklmnopqrstuvwxyz'):
        if letter not in initial:
            continue

        l = ''.join([c for c in initial if c.lower() != letter])
        polymer = polymerization(l)
        min_polymer = len(polymer) if min_polymer == -1 or len(polymer) < min_polymer else min_polymer

    return min_polymer


def polymerization(l):
    i = 0
    while i < len(l) - 1: 
        c = l[i]
        next = l[i+1]
        if c != next and c.lower() == next.lower():
            l = l[:i]+l[i+2:]
            i = max(0,i-1)
        else:
            i += 1

    return l