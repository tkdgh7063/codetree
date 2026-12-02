import sys
import heapq
input = sys.stdin.readline
print = sys.stdout.write

def sol(n):
    dp = [0] * 1001
    dp[1:3] = [1,2]
    for i in range(3, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n] % 10007

n = int(input())
print(str(sol(n)))