import re
from python.libraries.utils import split_every_n

def handle_part_1(lines: list[str]) -> int:
    total = 0

    for barcode in lines:
        total += min_size(barcode)

    return total


def handle_part_2(lines: list[str]) -> int:
    barcode = "".join(lines)
    return min_size(barcode)

def compare(a, b) -> bool:
    same = True

    for x,y in zip(a,b):
        if x != '?' and y != '?' and x != y:
            same = False
        if not same:
            break

    return same

def min_size(barcode):
    sufficient = False
    size = 0

    while not sufficient and size < len(barcode):
        size += 1
        parts = split_every_n(barcode, size)
        sufficient = all(all(compare(parts[i], p) for p in parts) for i in range(len(parts)))

    return size