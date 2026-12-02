pattern = "roygbv"
instructions = []

file_path = "data/02.txt"
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        instructions.append(line.strip())

order = pattern[0] + pattern[:0:-1]  # "rvbgyo"
rank = {ch: i for i, ch in enumerate(order)}

# P1

for instruction in instructions:
    # P1
    print("Part 1: " + instruction)
    steps = 0
    current = 0
    for c in instruction:
        current += 1
        if current >= len(pattern):
            current = 0
        steps += 1
        while pattern[current] != c:
            current += 1
            if current >= len(pattern):
                current = 0
            steps += 1    
    print(steps)

    # P2
    sorted_instruction = "".join(sorted(instruction, key=lambda ch: rank[ch]))
    print("Part 2: " + sorted_instruction)
    steps = 0
    current = 0
    for c in sorted_instruction:
        current += 1
        if current >= len(pattern):
            current = 0
        steps += 1
        while pattern[current] != c:
            current += 1
            if current >= len(pattern):
                current = 0
            steps += 1
    print(steps)