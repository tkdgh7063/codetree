import sys
from collections import deque

input = sys.stdin.readline

N, M, K, X = map(int, input().split())

# 도시 번호 1~N
# 도시 연결 상태 인접리스트
graph = [[] for _ in range(N+1)]
for _ in range(M):
    A, B = map(int, input().split())
    graph[A].append(B)

dist = [-1] * (N+1)
dist[X] = 0

def bfs(start):
    queue = deque([start])
    
    while queue:
        cur = queue.popleft()
        
        for nxt in graph[cur]:
            if dist[nxt] == -1:
                dist[nxt] = dist[cur] + 1
                queue.append(nxt)

bfs(X)

result = [str(i) for i in range(1, N + 1) if dist[i] == K]
if not result:
    print("-1")
else:
    sys.stdout.write("\n".join(result) + "\n")