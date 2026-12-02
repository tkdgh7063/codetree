import sys
input = sys.stdin.readline
print = sys.stdout.write

def sol(N):
    dp = [0] * 1001
    dp[1:3] = [1,3]
    for i in range(3, N+1):
        dp[i] = dp[i-1] + dp[i-2] * 2
    return dp[N] % 10007

N = int(input())
print(str(sol(N)))