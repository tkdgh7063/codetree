import sys
from collections import deque

input = sys.stdin.readline
print = sys.stdout.write

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

def bfs(x, y):
    queue = deque()
    queue.append((x, y))
    
    ans[x][y] = 0
    while queue:
        x, y = queue.popleft()
        
        # [x-1][y], [x+1][y], [x][y-1], [x][y+1]
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]
            
            if 0 <= nx < n and 0 <= ny < m:
                if arr[nx][ny] == 1 and ans[nx][ny] == -1:
                    queue.append((nx, ny))
                    ans[nx][ny] = ans[x][y] + 1

n, m = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(n)]
ans = [[-1 if arr[i][j] == 1 else 0 for j in range(m)] for i in range(n)]

for i in range(n):
    for j in range(m):
        if arr[i][j] == 2:
            bfs(i, j)
            break
    if arr[i][j] == 2:
        break

for row in ans:
    print(" ".join(map(str, row)) + "\n")