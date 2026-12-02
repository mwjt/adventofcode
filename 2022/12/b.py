from collections import deque 

heightmap = []

with open("input.txt", 'r') as file:
    for line_number, line in enumerate(file, 1):
        line = line.strip()
        if line:
            heightmap.append(line.strip())

adj = [[None for x in range(len(heightmap[0]))] for y in range(len(heightmap))]
start = None
ends = []

for i in range(len(heightmap)):
    for j in range(len(heightmap[0])):
        if heightmap[i][j] == 'S':
            heightmap[i] = heightmap[i].replace('S','a')
            ends.append([i,j])
        elif heightmap[i][j] == 'E':
            start = [i,j]
            heightmap[i] = heightmap[i].replace('E','z')
        elif heightmap[i][j] == 'a':
            ends.append([i,j])

for i in range(len(heightmap)):
    for j in range(len(heightmap[0])):
        curr = ord(heightmap[i][j])
        currAdj = []
        if i > 0 and ord(heightmap[i-1][j]) >= curr-1:
            currAdj.append([i-1, j])
        if i < len(heightmap)-1 and ord(heightmap[i+1][j]) >= curr-1:
            currAdj.append([i+1, j])
        if j > 0 and ord(heightmap[i][j-1]) >= curr-1:
            currAdj.append([i, j-1])
        if j < len(heightmap[0])-1 and ord(heightmap[i][j+1]) >= curr-1:
            currAdj.append([i, j+1])
        adj[i][j] = currAdj


par = [[-1 for x in range(len(heightmap[0]))] for y in range(len(heightmap))]
dist = [[float('inf') for x in range(len(heightmap[0]))] for y in range(len(heightmap))]
res = []
q = deque()
dist[start[0]][start[1]] = 0
q.append(start)

while q:
    curr = q.popleft()
    
    for x in adj[curr[0]][curr[1]]:
        if dist[x[0]][x[1]] == float('inf'):
            par[x[0]][x[1]] = par[curr[0]][curr[1]]
            dist[x[0]][x[1]] = dist[curr[0]][curr[1]] + 1
            q.append(x)

shortest = float('inf')
for end in ends:
    if dist[end[0]][end[1]] < shortest:
        shortest = dist[end[0]][end[1]]

print(shortest)