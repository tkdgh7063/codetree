import sys

input = sys.stdin.readline


def solve():
    blocks = {
        "I": [
            [(-1, 0), (0, 0), (1, 0), (2, 0)],
            [(0, -1), (0, 0), (0, 1), (0, 2)],
        ],
        "S": [
            [(0, 1), (0, 0), (1, 0), (1, -1)],
            [(-1, 0), (0, 0), (0, 1), (1, 1)],
        ],
        "Z": [
            [(1, -1), (0, 0), (0, -1), (-1, 0)],
            [(0, 0), (0, 1), (-1, 0), (-1, -1)],
        ],
        "T": [
            [(0, 0), (-1, 0), (1, 0), (0, 1)],
            [(0, 0), (-1, 0), (1, 0), (0, -1)],
            [(0, 0), (0, -1), (0, 1), (-1, 0)],
            [(0, 0), (0, -1), (0, 1), (1, 0)],
        ],
        "O": [
            [(0, 0), (1, 0), (0, 1), (1, 1)],
        ],
        "L": [
            [(0, 0), (0, 1), (0, 2), (1, 0)],
            [(0, 0), (-2, 0), (-1, 0), (0, 1)],
            [(0, 0), (-1, 0), (0, -1), (0, -2)],
            [(0, 0), (0, -1), (1, 0), (2, 0)],
        ],
        "J": [
            [(0, 0), (0, 1), (0, 2), (-1, 0)],
            [(0, 0), (0, -1), (-1, 0), (-2, 0)],
            [(0, 0), (1, 0), (0, -1), (0, -2)],
            [(0, 0), (0, 1), (1, 0), (2, 0)],
        ],
    }  # 각 테트로미노

    N, M = map(int, input().split())  # 행, 열
    grid = [list(map(int, input().split())) for _ in range(N)]

    max_sum = -float("inf")

    for i in range(N):
        for j in range(M):
            for block in blocks:
                for shape in blocks[block]:
                    curr_sum = 0
                    flag = True
                    for dx, dy in shape:
                        nx = i + dx
                        ny = j + dy
                        if 0 <= nx < N and 0 <= ny < M:
                            curr_sum += grid[nx][ny]
                        else:
                            flag = False
                            break
                    if flag:
                        max_sum = max(max_sum, curr_sum)

    print(max_sum)

    return


if __name__ == "__main__":
    solve()
