import sys

def sol(N):
    # N을 1로 만드는 방법의 최소값
    if N in [1, 2, 3]:
        dp = [0, 1, 1]
        return dp[N-1]
    dp = [0] * (N+1)
    dp[0], dp[1], dp[2], dp[3] = 0, 0, 1, 1
    for i in range(4, N+1):
        m = dp[i-1] + 1
        if i % 2 == 0:
            m = min(m, dp[int(i//2)] + 1)
        if i % 3 == 0:
            m = min(m, dp[int(i//3)] + 1)
        dp[i] = m
    return dp[N]

N = int(sys.stdin.readline())
sys.stdout.write(str(sol(N))+"\n")