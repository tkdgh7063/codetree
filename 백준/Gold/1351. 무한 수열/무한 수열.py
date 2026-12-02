import sys
sys.setrecursionlimit(10**6)

def solve(n):
    if n in dp:
        return dp[n]
    else:
        dp[n] = solve(n // P) + solve(n // Q)
        return dp[n]

N, P, Q = map(int, sys.stdin.readline().split())
dp = {0: 1}
print(solve(N))