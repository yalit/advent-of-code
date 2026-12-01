def handle_part_1(lines: list[str]) -> int:
    counts = {}
    for i in lines:
        if i not in counts:
            counts[i] = 0
        counts[i]+=1
    
    items = sorted([(int(v),int(k)) for k,v in counts.items()])[-3:]

    return items[0][1]*items[1][1]*items[2][1]


def handle_part_2(lines: list[str]) -> int:
    counts = {}
    for i in lines:
        if i not in counts:
            counts[i] = 0
        counts[i]+=1
    
    items = sorted([(int(v),int(k)) for k,v in counts.items()])[:3]

    return items[0][1]*items[1][1]*items[2][1]
