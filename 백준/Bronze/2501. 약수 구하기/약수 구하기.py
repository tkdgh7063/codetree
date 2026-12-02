import sys

N, K = map(int, sys.stdin.readline().split())
a = list()
for i in range(1, N+1):
    if N % i == 0:
        a.append(i)
print(a[K-1] if K-1 < len(a) else 0)