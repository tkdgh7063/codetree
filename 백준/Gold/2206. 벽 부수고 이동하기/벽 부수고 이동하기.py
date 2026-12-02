from collections import deque

N, M = map(int, input().split())
grid = [list(map(int, input().strip())) for _ in range(N)]

delta = [(1, 0), (-1, 0), (0, -1), (0, 1)]

dist = [[[0] * 2 for _ in range(M)] for _ in range(N)] # 행, 열, 벽

def bfs(x, y):
    queue = deque()
    
    queue.append((x, y, 0))
    dist[x][y][0] = 1
    
    while queue:
        cx, cy, wall = queue.popleft()
        
        for dx, dy in delta:
            nx = cx + dx
            ny = cy + dy
            if 0 <= nx < N and 0 <= ny < M:
                if grid[nx][ny] == 0 and dist[nx][ny][wall] == 0:
                    dist[nx][ny][wall] = dist[cx][cy][wall] + 1
                    queue.append((nx, ny, wall))
                if grid[nx][ny] == 1 and wall == 0 and dist[nx][ny][1] == 0:
                    dist[nx][ny][1] = dist[cx][cy][0] + 1
                    queue.append((nx, ny, 1))


bfs(0, 0)

d0 = dist[N-1][M-1][0]
d1 = dist[N-1][M-1][1]

if d0 == 0:
    if d1 == 0:
        print(-1)
    else:
        print(d1)
elif d1 == 0:
    print(d0)
else:
    print(min(d0, d1))