import sys
from collections import deque

input = sys.stdin.readline


def solve():
    N, M = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(M)]

    # 오른쪽, 아래 이동 가능
    # 1이면 갈 수 있고, 0이면 갈 수 없음

    delta = [(0, 1), (1, 0)]

    def bfs():
        queue = deque()
        visited = [[False] * N for _ in range(M)]

        queue.append((0, 0))
        visited[0][0] = True

        while queue:
            cx, cy = queue.popleft()

            if cx == M - 1 and cy == N - 1:
                return True

            for dx, dy in delta:
                nx = cx + dx
                ny = cy + dy
                if (
                    0 <= nx < M
                    and 0 <= ny < N
                    and not visited[nx][ny]
                    and grid[nx][ny] == 1
                ):
                    visited[nx][ny] = True
                    queue.append((nx, ny))

        return False

    answer = bfs()
    if answer:
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    solve()
