import sys
from collections import deque
input = sys.stdin.readline
# print = sys.stdout.write

N = int(input())
E = int(input())
graph = [[0] * N for _ in range(N)]
for _ in range(E):
    a,b = map(lambda x: int(x)-1, input().split())
    graph[a][b] = 1
    graph[b][a] = 1
# 그래프 완성
visited = [0] * N # 총 컴퓨터 개수
stack = deque([0])
visited[0] = 1
while stack:
    v = stack.popleft()
    for i in range(N):
        if graph[v][i] == 1 and visited[i] == 0:
            visited[i] = 1
            stack.append(i)
print(visited.count(1)-1)