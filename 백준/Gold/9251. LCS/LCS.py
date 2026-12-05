import sys

input = sys.stdin.readline


def solve():
    A = input().strip()
    B = input().strip()

    N = len(A)
    M = len(B)

    # dp[i][j] = A의 i번째, B의 j번째까지 고려했을 때 LCS의 최대 길이
    dp = [[0] * (M + 1) for _ in range(N + 1)]

    for i in range(1, N + 1):
        for j in range(1, M + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    print(dp[N][M])

    return


if __name__ == "__main__":
    solve()
