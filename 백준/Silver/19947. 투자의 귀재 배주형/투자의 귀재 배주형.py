import sys

input = sys.stdin.readline
print = sys.stdout.write

def solve(H, Y):
    dp = [None] * 11
    dp[0] = H
    for i in range(1, 11):
        dp[i] = int(dp[i-1] * 1.05)
        if i >= 3:
            dp[i] = max(dp[i], int(dp[i-3] * 1.2))
        if i >= 5:
            dp[i] = max(dp[i], int(dp[i-5] * 1.35))
    return dp[Y]

H, Y = map(int, input().split())
print(str(solve(H, Y)))