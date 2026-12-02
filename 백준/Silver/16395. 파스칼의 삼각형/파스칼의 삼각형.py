import sys
input = sys.stdin.readline
print = sys.stdout.write

n, k = map(int, input().split())
n, k = n-1, k-1
ans = 1
if k > n / 2: k = n - k
for i in range(k):
    ans *= n - i
for i in range(k, 1, -1):
    ans //= i
print(str(ans))