import sys

def P(N):
    dp = [0] * (N + 1)
    dp[:6] = [0, 1, 1, 1, 2, 2]
    for i in range(6, N+1):
        dp[i] = dp[i-5] + dp[i-1]
    return dp[N]

T = int(sys.stdin.readline())
for _ in range(T):
    N = int(sys.stdin.readline())
    sys.stdout.write(str(P(N))+"\n")