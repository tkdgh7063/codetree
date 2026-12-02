import sys

input = sys.stdin.readline


def solve():
    N = int(input())
    M = int(input())
    dist = [[float("inf")] * N for _ in range(N)]
    for i in range(N):
        dist[i][i] = 0

    for _ in range(M):
        a, b, c = map(int, input().split())
        a -= 1
        b -= 1
        dist[a][b] = min(dist[a][b], c)

    for k in range(N):
        for i in range(N):
            for j in range(N):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    for row in dist:
        print(*(0 if x == float("inf") else x for x in row))


if __name__ == "__main__":
    solve()
