import sys
input = sys.stdin.readline
print = sys.stdout.write

def fib(n):
    dp = [0] * 10001
    dp[1] = 1
    for i in range(2, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

n = int(input())
print(str(fib(n)))