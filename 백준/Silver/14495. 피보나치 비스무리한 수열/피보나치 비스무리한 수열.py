import sys
input = sys.stdin.readline
print = sys.stdout.write

def sol(n):
    dp = [0] * 117
    dp[1:4] = [1,1,1]
    for i in range(4, n+1):
        dp[i] = dp[i-1] + dp[i-3]
    return dp[n]

n = int(input())
print(str(sol(n)))