import sys

input = sys.stdin.readline
print = sys.stdout.write
sys.setrecursionlimit(10**6)

def dfs(node):
    visited[node] = True

    for n in graph[node]:
        if not visited[n]:
            dfs(n)
    return


N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

visited = [False] * (N + 1)
ans = 0
for node in range(1, N + 1):
    if not visited[node]:
        dfs(node)
        ans += 1
print(str(ans))
