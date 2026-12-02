import sys
input = sys.stdin.readline
print = sys.stdout.write

def fib(n):
    dp = [0] * 41
    dp[1:3] = [1,1]
    for i in range(3, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

n = int(input())
print(str(fib(n))+" "+str(n-2))