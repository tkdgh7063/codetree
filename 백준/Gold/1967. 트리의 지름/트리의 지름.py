import sys
from collections import defaultdict

sys.setrecursionlimit(10**6)

input = sys.stdin.readline


def solve():
    N = int(input())

    tree = defaultdict(list)
    for _ in range(N - 1):
        u, v, w = map(int, input().split())
        tree[u].append((v, w))
        tree[v].append((u, w))

    dist = [-1] * (N + 1)

    def dfs(curr, parent, curr_dist):
        dist[curr] = curr_dist

        for child, weight in tree[curr]:
            if child != parent:
                dfs(child, curr, curr_dist + weight)

    dfs(1, 0, 0)
    max_dist = -1
    max_idx = -1
    for i in range(1, N + 1):
        if dist[i] > max_dist:
            max_dist = dist[i]
            max_idx = i

    dist = [-1] * (N + 1)
    dfs(max_idx, 0, 0)
    print(max(dist))


if __name__ == "__main__":
    solve()
