import sys

input = sys.stdin.readline
INF = sys.maxsize

# 간선 처리
N, M = map(int, input().split())
edges = []
for _ in range(M):
    A, B, C = map(int, input().split())
    edges.append((A, B, C))

dist = [INF] * (N+1)
dist[1] = 0

cycle = False
for i in range(N):
    for u, v, w in edges:
        if dist[u] != INF and dist[v] > dist[u]+w:
            dist[v] = dist[u] + w
            if i == N-1:
                cycle = True

if cycle:
    print(-1)
else:
    for i in range(2, N+1):
        print(-1 if dist[i] == INF else dist[i])