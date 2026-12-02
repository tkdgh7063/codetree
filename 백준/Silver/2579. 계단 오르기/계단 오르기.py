import sys
input = sys.stdin.readline
print = sys.stdout.write

def sol(N):
    score = [None] * (N)
    for i in range(0, N):
        score[i] = int(input())
    if N == 1:
        return score[0]
    elif N == 2:
        return sum([score[0], score[1]])
    else:
        dp = [0] * (N+1)
        dp[1:3] = [score[0], score[0]+score[1]]
        dp[3] = max(score[0]+score[2], score[1]+score[2])
        for i in range(4, N+1):
            dp[i] = max(dp[i-2]+score[i-1], dp[i-3]+score[i-1]+score[i-2])
        return dp[N]

N = int(input())
print(str(sol(N)))