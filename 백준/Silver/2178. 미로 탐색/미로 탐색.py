import sys
from collections import deque

N, M = map(int, sys.stdin.readline().split())
# 미로 생성
maze = []
for _ in range(N):
    maze.append(list(map(int, sys.stdin.readline().strip())))

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

queue = deque([(0, 0)])
while queue:
    x, y = queue.popleft()
    
    if x == N-1 and y == M-1:
        break
    
    for i in range(4):
        nx, ny = x+dx[i], y+dy[i]
        
        if 0 <= nx < N and 0 <= ny < M and maze[nx][ny] == 1:
            maze[nx][ny] = maze[x][y] + 1
            queue.append((nx, ny))

print(maze[N-1][M-1])