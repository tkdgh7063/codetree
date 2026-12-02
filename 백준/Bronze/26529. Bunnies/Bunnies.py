import sys
input = sys.stdin.readline
print = sys.stdout.write

def fib(n):
    dp = [None] * 91
    dp[:2] = [0, 1]
    for i in range(2, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

for _ in range(int(input())):
    print(str(fib(int(input())+1))+"\n")