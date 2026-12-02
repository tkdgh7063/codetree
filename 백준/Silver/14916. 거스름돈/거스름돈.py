import sys
input = sys.stdin.readline
print = sys.stdout.write

def sol(n):
    dp = [200001] * 100001
    dp[0] = 0
    coins = [2, 5]
    for i in range(1, n+1):
        for coin in coins:
            if i >= coin and dp[i-coin] + 1 < dp[i]:
                dp[i] = dp[i-coin] + 1
    return dp[n] if dp[n] != 200001 else -1

n = int(input())
print(str(sol(n)))