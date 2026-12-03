def handle_part_1(lines: list[str]) -> int:
    return sum([int(x) for x in lines])


def handle_part_2(lines: list[str]) -> int:
    frequencies = set([0])
    
    freq = [int(x) for x in lines]
    i = 0
    current = freq[i]

    while True:
        i = (i+1) % len(freq)
        current += freq[i]
        if current in frequencies:
            break
        frequencies.add(current)

    return current
