import re
from functools import reduce

def handle_part_1(lines: list[str]) -> int:
    log = sorted([get_data_fom_log_line(line) for line in lines])

    guards = {}
    current_guard = -1
    current_start_fell_asleep = -1
    for d, g in log:
        if g.startswith("Guard"): 
            current_guard = get_guard_id(g)

        if g.startswith("Guard"):
            if current_guard not in guards:
                guards[current_guard]= [0 for _ in range(60)]

        if g.startswith("falls"):
            current_start_fell_asleep = d[4]

        if g.startswith("wakes"):
            for i in range(current_start_fell_asleep, d[4]):
                guards[current_guard][i] += 1
            
    best_guard = sorted([(sum(hours), id, hours) for id, hours in guards.items()])[-1]

    best_min = reduce(
        lambda result, current: result if current[1] <= result[1] else current, 
        enumerate(best_guard[2]),
        (-1,-1)
    )
    return best_guard[1] * best_min[0]


def handle_part_2(lines: list[str]) -> int:
    log = sorted([get_data_fom_log_line(line) for line in lines])

    guards = {}
    current_guard = -1
    current_start_fell_asleep = -1
    for d, g in log:
        if g.startswith("Guard"): 
            current_guard = get_guard_id(g)

        if g.startswith("Guard"):
            if current_guard not in guards:
                guards[current_guard]= [0 for _ in range(60)]

        if g.startswith("falls"):
            current_start_fell_asleep = d[4]

        if g.startswith("wakes"):
            for i in range(current_start_fell_asleep, d[4]):
                guards[current_guard][i] += 1


    guards_data = sorted(
        [(sum(hours), id, reduce(
        lambda result, current: result if current[1] <= result[1] else current, 
        enumerate(hours),
        (-1,-1)
    )) for id, hours in guards.items()],
    key=lambda x: x[2][1], reverse=True)

    g = guards_data[0]
    return g[1] * g[2][0]

def get_data_fom_log_line(line):
    timestamp, data= line.split("] ")
    m = re.match(r'\[([\d]+)-([\d]+)-([\d]+) ([\d]+):([\d]+)', timestamp)
    if not m:
        return ()

    return (tuple(map(int, m.groups())), data)

def get_guard_id(g):
    m = re.match(r'Guard #([\d]+).*', g)
    if not m:
        return -1
    return int(m.groups()[0])