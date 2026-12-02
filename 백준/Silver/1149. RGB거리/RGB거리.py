import sys

input = sys.stdin.readline


def solve():
    # 집은 이웃해있는 집의 색과 같으면 안 됨
    N = int(input())
    costs = [tuple(map(int, input().split())) for _ in range(N)]  # R,G,B

    # DP = 이전에 골랐던 색을 고르지 않도록 하면 됨
    prev = list(costs[0])

    for i in range(1, N):
        r, g, b = costs[i]

        prev = [
            min(prev[1], prev[2]) + r,
            min(prev[0], prev[2]) + g,
            min(prev[0], prev[1]) + b,
        ]

    print(min(prev))


if __name__ == "__main__":
    solve()
