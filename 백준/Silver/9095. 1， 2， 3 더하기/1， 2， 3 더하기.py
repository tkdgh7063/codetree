import sys

def sol(N):
    # 정수 N을 1, 2, 3의 합으로 나타낼 수 있는 방법의 수를 리턴
    dp = [0, 1, 2, 4]
    num = [1, 2, 3]
    for i in range(4, N+1):
        w = 0
        for n in num:
            w += dp[i-n]
        dp.append(w)
    return dp[N]

T = int(sys.stdin.readline())
for _ in range(T):
    n = int(sys.stdin.readline())
    sys.stdout.write(str(sol(n))+'\n')