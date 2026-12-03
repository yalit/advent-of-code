def handle_part_1(lines: list[str]) -> int:
    program = lines[0]
    waypoints = {"r":0, "o": 1, "y": 2, "g": 3, "b":4, "v":5}

    distance=0
    current = "r"

    for c in program:
        if c == current:
            distance += 6
        else:
            distance = distance + ((waypoints[c] - waypoints[current]) % 6)
        current = c

    return distance


def handle_part_2(lines: list[str]) -> int:
    program = list(lines[0])
    waypoints = list("roygbv")
    waypoints_pos = {"r":0, "o": 1, "y": 2, "g": 3, "b":4, "v":5}

    distance=0
    current = "r"

    def find_max_next(position, available):
        c = position
        while c not in available:
            c = waypoints[(waypoints_pos[c]-1)%6]
        return c

    while program:
        next = find_max_next(current, program)
        if next == current:
            distance += 6
        else:
            distance += (waypoints_pos[next] - waypoints_pos[current]) % 6
        current = next
        program.remove(current)

    return distance