from pathlib import Path
from itertools import islice

ids: dict[int, int] = {}

file_path = "data/01.txt"
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        id = int(line.strip())
        if id:
            ids[id] = ids.get(id, 0) + 1

ids_desc = sorted(ids.items(), key=lambda pair: pair[1], reverse=True)

# P1

print(ids_desc[0][0] * ids_desc[1][0] * ids_desc[2][0])

# P2

n = len(ids_desc)
print(ids_desc[n-1][0] * ids_desc[n-2][0] * ids_desc[n-3][0])