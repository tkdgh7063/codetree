import sys
from collections import deque

input = sys.stdin.readline
#print = sys.stdout.write

dx = [-1, 1, 0, 0, 0, 0]
dy = [0, 0, -1, 1, 0, 0]
dh = [0, 0, 0, 0, -1, 1]

def bfs(ripe):
    queue = deque(ripe)
    
    while queue:
        h, x, y = queue.popleft()
        
        for i in range(6):
            nh, nx, ny = h + dh[i], x + dx[i], y + dy[i]
            
            if 0 <= nh < H and 0 <= nx < N and 0 <= ny < M:
                if tomato[nh][nx][ny] == 0:
                    tomato[nh][nx][ny] = tomato[h][x][y] + 1
                    queue.append((nh, nx, ny))


M, N, H = map(int, input().split())
tomato = [[list(map(int, input().split())) for _ in range(N)] for _ in range(H)]

ripe = []
tomato_count = 0
for h in range(H):
    for i in range(N):
        for j in range(M):
            if tomato[h][i][j] != -1:
                if tomato[h][i][j] == 1:
                    ripe.append((h, i, j))
                tomato_count += 1

if len(ripe) == tomato_count:
    print("0\n")
else:
    bfs(ripe)
    
    max_days = 0
    for h in range(H):
        for i in range(N):
            for j in range(M):
                if tomato[h][i][j] == 0:  # 익지 않은 토마토가 남아 있다면 -1 출력
                    print(-1)
                    exit(0)
                max_days = max(max_days, tomato[h][i][j])

    print(max_days - 1)  # 1부터 시작했으므로 -1 보정