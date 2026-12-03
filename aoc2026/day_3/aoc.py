def handle_part_1(lines: list[str]) -> int:
    trees = set()

    for r, row in enumerate(lines):
        for c, col in enumerate(row):
            if col == '#':
                trees.add((r,c))

    total = 0
    w = len(lines)
    for r, row in enumerate(lines):
        for c, col in enumerate(row):
            if col == '.':
                continue

            s = 1
            while s < w - c:
                if ((r+s),c) in trees and (r,(c+s)) in trees and ((r+s),(c+s)) in trees:
                    total += 1
                s += 1
                 
    return total


def handle_part_2(lines: list[str]) -> int:
    trees = set()
    
    for r, row in enumerate(lines):
        for c, col in enumerate(row):
            if col == '#':
                trees.add((r,c))

    total = 0
    w = len(lines)
    for r, row in enumerate(lines):
        for c, col in enumerate(row):
            if col == '.':
                continue

            dr = 1
            while dr < w - r:
                dc = 0
                while dc < w - c:
                    if ((r+dr),(c+dc)) in trees and ((r-dc),(c+dr)) in trees and ((r+dr-dc),(c+dr+dc)) in trees:
                        total += 1
                    dc += 1
                dr += 1
                    
    return total
