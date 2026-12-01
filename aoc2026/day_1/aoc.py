from collections import Counter
from python.libraries.array import product

def handle_part_1(lines: list[str]) -> int:
    counts = Counter(lines)    
    items = sorted([(int(v),int(k)) for k,v in counts.items()])[-3:]
    return product([v for _,v in items])


def handle_part_2(lines: list[str]) -> int:
    counts = Counter(lines)
    items = sorted([(int(v),int(k)) for k,v in counts.items()])[:3]
    return product([v for _,v in items])
