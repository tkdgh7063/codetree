import sys
from collections import deque

input = sys.stdin.readline


def solve():
    # 적록색약 = 빨간색(R), 초록색(G)을 동일하게 판단
    # 적록색약이 아닌 사람이 봤을 때의 구역 개수
    # 적록색약인 사람이 봤을 때의 구역 개수
    # 위 2가지를 공백으로 구분해 출력

    N = int(input())
    painting = [list(input().strip()) for _ in range(N)]

    delta = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def count_zones():
        count = 0
        visited = [[False] * N for _ in range(N)]

        def bfs(i, j, color):
            queue = deque()

            queue.append((i, j))
            visited[i][j] = True

            while queue:
                cx, cy = queue.popleft()

                for dx, dy in delta:
                    nx = cx + dx
                    ny = cy + dy
                    if (
                        0 <= nx < N
                        and 0 <= ny < N
                        and not visited[nx][ny]
                        and painting[nx][ny] == color
                    ):
                        visited[nx][ny] = True
                        queue.append((nx, ny))

        for i in range(N):
            for j in range(N):
                if not visited[i][j]:
                    bfs(i, j, painting[i][j])
                    count += 1

        return count

    # 적록색약이 아닌 경우
    zone1 = count_zones()

    for i in range(N):
        for j in range(N):
            if painting[i][j] == "G":
                painting[i][j] = "R"

    zone2 = count_zones()

    print(zone1, zone2)

    return


if __name__ == "__main__":
    solve()
