import sys
from collections import defaultdict

sys.setrecursionlimit(10**6)

input = sys.stdin.readline


def solve():
    N, M, R = map(int, input().split())
    edges = [tuple(map(int, input().split())) for _ in range(M)]

    graph = defaultdict(list)
    for u, v in edges:
        u -= 1
        v -= 1

        graph[u].append(v)
        graph[v].append(u)

    for k in graph:
        graph[k].sort()

    seq = []
    visited = [False] * N

    def dfs(node):
        visited[node] = True

        seq.append(node)

        for next_node in graph[node]:
            if not visited[next_node]:
                dfs(next_node)

    dfs(R - 1)

    answer = [0] * N
    for idx, val in enumerate(seq):
        answer[val] = idx + 1
    print(*answer, sep="\n")


if __name__ == "__main__":
    solve()
