import sys

N, M = map(int, sys.stdin.readline().split())
num = list(map(int, sys.stdin.readline().split()))
sum_arr = [0] * (N + 1)
for i in range(1, N + 1):
    sum_arr[i] = sum_arr[i-1] + num[i-1]
for _ in range(M):
    i, j = map(int, sys.stdin.readline().split())
    sys.stdout.write(str(sum_arr[j] - sum_arr[i-1])+"\n")