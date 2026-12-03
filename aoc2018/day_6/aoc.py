from python.libraries.array import dist

def handle_part_1(lines: list[str]) -> int:
    points = set()
    min_r, max_r, min_c, max_c = 10**9, -1, 10**9, -1
    for c,r in [map(int, l.split(", ")) for l in lines]:
        points.add((r,c))

        min_r, max_r, min_c, max_c = min(min_r,r), max(max_r, r), min(min_c, c), max(max_c, c)

    closest = {}
    areas = {p: 0 for p in points}
    
    for r in range(min_r, max_r+1):
        for c in range(min_c, max_c+1):
            distances = [((pr,pc), dist((pr,pc), (r,c))) for pr, pc in points]
            min_dist = min([d for _,d in distances])
            min_points = [d for d in distances if d[1] == min_dist]
            if len(min_points) > 1:
                continue

            closest[(r,c)] = min_points[0][0]
            areas[min_points[0][0]] += 1

    infinite_areas = set([p for (r,c), p in closest.items() if r in (min_r, max_r) or c in (min_c, max_c)])
    return max([s for p, s in areas.items() if p not in infinite_areas])


def handle_part_2(lines: list[str]) -> int:
    points = set()
    min_r, max_r, min_c, max_c = 10**9, -1, 10**9, -1
    for c,r in [map(int, l.split(", ")) for l in lines]:
        points.add((r,c))

        min_r, max_r, min_c, max_c = min(min_r,r), max(max_r, r), min(min_c, c), max(max_c, c)

    closest = {}

    for r in range(min_r, max_r+1):
        for c in range(min_c, max_c+1):
            distances = [((pr,pc), dist((pr,pc), (r,c))) for pr, pc in points]
            total_dist = sum([d for _,d in distances])

            closest[(r,c)] = total_dist

    threshold = 32 if len(lines) < 10 else 10000

    total = 0
    for p, t in closest.items():
        if t < threshold:
            total += 1

    return total
