import sys

input = sys.stdin.readline
print = sys.stdout.write

def solve(n):
    dp = [None] * 81
    dp[0], dp[1] = 0, 1
    for i in range(2, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return (dp[n] * 2 + dp[n-1]) * 2

print(str(solve(int(input()))))