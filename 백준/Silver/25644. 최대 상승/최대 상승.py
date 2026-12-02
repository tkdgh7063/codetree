import sys

input = sys.stdin.readline
print = sys.stdout.write

def solve(prices, N):
    min_price = float('inf')
    max_profit = 0
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit:
            max_profit = price - min_price
    return max_profit

N = int(input())
a = list(map(int, input().split()))
print(str(solve(a, N)))