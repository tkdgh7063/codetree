import sys
from collections import deque

input = sys.stdin.readline


def solve():
    N, M = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(N)]

    visited = [[False] * M for _ in range(N)]

    delta = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    def bfs(x, y):
        queue = deque()

        queue.append((x, y))
        visited[x][y] = True

        area = 0

        while queue:
            cx, cy = queue.popleft()

            area += 1

            for dx, dy in delta:
                nx = cx + dx
                ny = cy + dy

                if (
                    0 <= nx < N
                    and 0 <= ny < M
                    and not visited[nx][ny]
                    and grid[nx][ny] == 1
                ):
                    visited[nx][ny] = True
                    queue.append((nx, ny))

        return area

    painting_count = 0
    max_area = 0

    for i in range(N):
        for j in range(M):
            if grid[i][j] == 1 and not visited[i][j]:
                painting_count += 1
                area = bfs(i, j)
                max_area = max(max_area, area)

    print(painting_count)
    print(max_area)


if __name__ == "__main__":
    solve()
