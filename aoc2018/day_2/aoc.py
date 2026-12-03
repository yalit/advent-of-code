from collections import Counter

def handle_part_1(lines: list[str]) -> int:
    twos = 0
    threes = 0

    for l in lines:
        c = Counter(l)
        twos += 1 if len([v for v in c.values() if v == 2]) > 0 else 0
        threes += 1 if len([v for v in c.values() if v == 3]) > 0 else 0

    return twos * threes


def handle_part_2(lines: list[str]) -> str:
    def compare(s1, s2):
        comp = [(i,(c1,c2)) for i, (c1,c2) in enumerate(zip(s1, s2)) if c1 != c2]

    for i, s1 in enumerate(lines):
        for s2 in lines[i+1:]:
            comp = [(i,(c1,c2)) for i, (c1,c2) in enumerate(zip(s1, s2)) if c1 != c2]
            if len(comp) == 1:
                idx = comp[0][0]
                return s1[:idx]+s1[idx+1:]

    return "Nothing found"
