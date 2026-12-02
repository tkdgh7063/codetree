import sys

input = sys.stdin.readline
print = sys.stdout.write

def solve(n):
    dp = [None] * 11
    dp[0], dp[1], dp[2] = 0, 0, 1
    for i in range(3, n+1):
        dp[i] = dp[i-1] + (i-1)
    return dp[n]

print(str(solve(int(input()))))