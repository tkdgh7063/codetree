import sys

N, K = map(int, sys.stdin.readline().split())
coins = [None] * N
for i in range(N):
    coins[i] = int(sys.stdin.readline())
num = 0
for coin in coins[::-1]:
    if K >= coin:
        num += K // coin
        K %= coin
sys.stdout.write(str(num) + "\n")