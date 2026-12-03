trees = []

file_path = "data/03.txt"
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        s_line = line.strip()
        if s_line:
            n = len(s_line)
            tree_line = [False] * n
            for i in range(n):
                if s_line[i] == '#':
                    tree_line[i] = True
            trees.append(tree_line)

# P1
rows = len(trees)
cols = len(trees[0]) if rows else 0
max_s = min(rows, cols)

squares = 0
for s in range(2, max_s + 1):
    d = s -1 
    for r in range(rows - d):
        for c in range(cols - d):
            if trees[r][c] and trees[r][c+d] and trees[r+d][c] and trees[r+d][c+d]:
                squares += 1
print("Part 1: " + str(squares))


# P2
squares = 0
for dr in range(rows):
    for dc in range(1, cols):
        if dr + dc >= rows or dr + dc >= cols:
            break
        for r in range(rows - dr - dc):
            for c in range(dr, cols - dc):
                if (
                    trees[r][c]
                    and trees[r + dc][c - dr]
                    and trees[r + dr][c + dc]
                    and trees[r + dr + dc][c + dc - dr]
                ):
                    squares += 1
print("Part 2: " + str(squares))