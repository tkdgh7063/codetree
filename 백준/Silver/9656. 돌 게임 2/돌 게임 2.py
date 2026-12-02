import sys

input = sys.stdin.readline
print = sys.stdout.write

def solve(n):
    dp = [None] * 10000
    dp[0], dp[1], dp[2], dp[3] = 'A', 'B', 'A', 'B'
    for i in range(4, n):
        if dp[i-1] == 'A' or dp[i-3] == 'A':
            dp[i] = 'B'
        elif dp[i-1] == 'B' or dp[i-3] == 'B':
            dp[i] = 'A'
    return 'CY' if dp[n-1] == 'A' else 'SK'

print(str(solve(int(input()))))