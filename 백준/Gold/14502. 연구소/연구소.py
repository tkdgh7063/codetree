import sys
from collections import deque

input = sys.stdin.readline


def solve():
    N, M = map(int, input().split())  # 행, 열

    grid = []
    blank = []  # 빈 칸 좌표
    virus = []  # 바이러스 좌표
    for i in range(N):
        row = list(map(int, input().split()))
        grid.append(row)

        for j in range(M):
            if row[j] == 0:
                blank.append((i, j))
            elif row[j] == 2:
                virus.append((i, j))

    delta = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def bfs():
        new_grid = [row[:] for row in grid]

        for x, y in wall:
            new_grid[x][y] = 1

        queue = deque()

        for x, y in virus:
            queue.append((x, y))

        while queue:
            cx, cy = queue.popleft()

            for dx, dy in delta:
                nx = cx + dx
                ny = cy + dy
                if 0 <= nx < N and 0 <= ny < M and new_grid[nx][ny] == 0:
                    new_grid[nx][ny] = 2
                    queue.append((nx, ny))

        count = 0
        for row in new_grid:
            count += row.count(0)

        return count

    answer = -1

    wall = []

    def backtracking(curr):
        if len(wall) == 3:
            # 해당 벽 3개의 BFS 진행
            nonlocal answer
            count = bfs()
            answer = max(answer, count)
            return

        for i in range(curr, len(blank)):
            wall.append(blank[i])
            backtracking(i + 1)
            wall.pop()

    backtracking(0)
    print(answer)


if __name__ == "__main__":
    solve()
