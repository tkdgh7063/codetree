import sys
from collections import deque

input = sys.stdin.readline
print = sys.stdout.write

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]


def bfs(ripe):
    queue = deque(ripe)
    
    while queue:
        x, y = queue.popleft()
        
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]
            
            if 0 <= nx < N and 0 <= ny < M:
                if tomato[nx][ny] == 0 and days[nx][ny] == -2:
                    days[nx][ny] = days[x][y] + 1
                    queue.append((nx, ny))


M, N = map(int, input().split())
tomato = [list(map(int, input().split())) for _ in range(N)]

ripe = []
for i in range(N):
    for j in range(M):
        if tomato[i][j] == 1:
            ripe.append((i, j))

if len(ripe) == M * N:
    print("0\n")
else:
    days = [[-2 if tomato[i][j] != -1 else -1 for j in range(M)] for i in range(N)]
    for r in ripe:
        days[r[0]][r[1]] = 0
    bfs(ripe)
    if any(-2 in row for row in days):
        print("-1\n")
    else:
        print(str(max(map(max, days))) + "\n")