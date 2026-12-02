import sys

input = sys.stdin.readline


def solve():
    N = int(input())

    min_dp = list(map(int, input().split()))
    max_dp = min_dp.copy()
    for _ in range(N - 1):
        curr = list(map(int, input().split()))

        min_dp = [
            min(min_dp[0], min_dp[1]) + curr[0],
            min(min_dp) + curr[1],
            min(min_dp[1], min_dp[2]) + curr[2],
        ]

        max_dp = [
            max(max_dp[0], max_dp[1]) + curr[0],
            max(max_dp) + curr[1],
            max(max_dp[1], max_dp[2]) + curr[2],
        ]

    print(max(max_dp), min(min_dp))

    return


if __name__ == "__main__":
    solve()
