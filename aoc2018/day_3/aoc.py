import re
from typing import Set, Tuple

def handle_part_1(claims: list[str]) -> int:
    claimed = set()
    commons = set()
    for claim in claims:
        matches = re.match('#(?P<id>[0-9]+) @ (?P<c>[0-9]+),(?P<r>[0-9]+): (?P<w>[0-9]+)x(?P<h>[0-9]+)', claim)
        if not matches:
            continue
        id, c,r,w,h = map(int, matches.groups())

        area = set()
        for a in range(r,r+h):
            for b in range(c,c+w):
                area.add((a,b))

        intersect = claimed.intersection(area)
        claimed = claimed.union(area)
        commons = commons.union(intersect)

    return len(commons)


def handle_part_2(claims: list[str]) -> int:
    for i, claim in enumerate(claims):
        idx, area = get_claim_data(claim)
        if idx == -1:
            continue

        intersect = False
        for j, claim_2 in enumerate(claims):
            if i == j:
                continue
            _, area_2 = get_claim_data(claim_2)
            intersect = area.intersection(area_2)

            if len(intersect) > 0:
                intersect = True
                break

        if not intersect:
            return idx

    return -1


def get_claim_data(claim) -> Tuple[int, Set[Tuple[int, int]]]:
    matches = re.match('#(?P<id>[0-9]+) @ (?P<c>[0-9]+),(?P<r>[0-9]+): (?P<w>[0-9]+)x(?P<h>[0-9]+)', claim)
    if not matches:
        return (-1, set())
    id, c,r,w,h = map(int, matches.groups())

    area = set()
    for a in range(r,r+h):
        for b in range(c,c+w):
            area.add((a,b))

    return (id, area)