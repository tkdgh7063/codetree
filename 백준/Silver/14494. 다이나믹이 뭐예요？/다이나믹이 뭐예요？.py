import sys

input = sys.stdin.readline
print = sys.stdout.write

def solve(m, n):
    # 행 m, 열 n
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = 1
    
    for i in range(m):
        for j in range(n):
            if i > 0:
                dp[i][j] += dp[i-1][j]
                
            if j > 0:
                dp[i][j] += dp[i][j-1]
            
            if i > 0 and j > 0:
                dp[i][j] += dp[i-1][j-1]

    return dp[m-1][n-1] % 1000000007

m, n = map(int, input().split())
print(str(solve(m, n)))