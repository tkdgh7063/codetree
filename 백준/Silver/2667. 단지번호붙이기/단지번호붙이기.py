import sys
from collections import deque

input = sys.stdin.readline


def solve():
    N = int(input())
    grid = [list(map(int, input().strip())) for _ in range(N)]

    visited = [[False] * N for _ in range(N)]

    delta = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def bfs(x, y):
        queue = deque()
        count = 0

        queue.append((x, y))
        visited[x][y] = True
        count += 1

        while queue:
            cx, cy = queue.popleft()

            for dx, dy in delta:
                nx = cx + dx
                ny = cy + dy
                if 0 <= nx < N and 0 <= ny < N:
                    if not visited[nx][ny] and grid[nx][ny] == 1:
                        visited[nx][ny] = True
                        queue.append((nx, ny))
                        count += 1

        return count

    estates = []
    for i in range(N):
        for j in range(N):
            if not visited[i][j] and grid[i][j] == 1:
                count = bfs(i, j)
                estates.append(count)

    estates.sort()

    print(len(estates))
    print(*estates, sep="\n")

    return


if __name__ == "__main__":
    solve()
