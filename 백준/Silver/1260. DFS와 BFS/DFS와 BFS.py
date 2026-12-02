import sys
from collections import deque
sys.setrecursionlimit(10**6)

def dfs(V, visited):
    visited.add(V)
    print(V, end=' ')
    
    for i in range(1, len(graph[V])):
        if graph[V][i] and i not in visited:
            dfs(i, visited)

def bfs(V, visited):
    queue = deque([V])
    
    while queue:
        current = queue.popleft()
        print(current, end=' ')
        for i in range(1, len((graph[current]))):
            if graph[current][i] and i not in visited:
                visited.add(i)
                queue.append(i)

N, M, V = map(int, sys.stdin.readline().split())
graph = [[False] * (N + 1) for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, sys.stdin.readline().split())
    graph[a][b] = True
    graph[b][a] = True

visited = set([V])
dfs(V, visited)
print()
visited = set([V])
bfs(V, visited)