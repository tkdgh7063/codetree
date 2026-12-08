import sys
from collections import defaultdict, deque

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

    for key in graph:
        graph[key].sort()

    def bfs(start):
        queue = deque()
        visited = [False] * N

        seq = []

        queue.append(start)
        visited[start] = True

        while queue:
            curr = queue.popleft()
            seq.append(curr)

            for next_node in graph[curr]:
                if not visited[next_node]:
                    visited[next_node] = True
                    queue.append(next_node)

        return seq

    seq = bfs(R - 1)

    answer = [0] * N
    for idx, node in enumerate(seq):
        answer[node] = idx + 1
    print(*answer, sep="\n")


if __name__ == "__main__":
    solve()
