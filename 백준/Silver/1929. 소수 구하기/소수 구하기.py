import sys

M, N = map(int, sys.stdin.readline().split())
num = [True for i in range(N+1)]
num[0], num[1] = False, False
i = 2
while i < N:
    if num[i]:
        for j in range(i+i, N+1, i):
            num[j] = False
    i += 1
for j in range(M, N+1):
    if num[j]:
        print(j)