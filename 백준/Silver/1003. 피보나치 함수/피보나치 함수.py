import sys

def sol(N):
    # N번째 피보나치 수를 구할 때 0과 1의 호출 횟수 리턴
    dp = [[1, 0], [0, 1]]
    for i in range(2, N+1):
        dp.append([dp[i-1][0]+dp[i-2][0], dp[i-1][1]+dp[i-2][1]])
    return dp[N]

T = int(sys.stdin.readline())
for _ in range(T):
    N = int(sys.stdin.readline())
    ans = sol(N)
    sys.stdout.write(str(ans[0]) + " " + str(ans[1]) + "\n")