import sys

N, M = map(int, sys.stdin.readline().split())
A = list(map(int, sys.stdin.readline().split()))
B = list(map(int, sys.stdin.readline().split()))

a_idx, b_idx = 0, 0
arr = [None] * (N+M)
arr_idx = 0
while a_idx < N and b_idx < M:
    if A[a_idx] <= B[b_idx]:
        arr[arr_idx] = A[a_idx]
        a_idx += 1
    else:
        arr[arr_idx] = B[b_idx]
        b_idx += 1
    arr_idx += 1

while a_idx < N:
    arr[arr_idx] = A[a_idx]
    arr_idx += 1
    a_idx += 1

while b_idx < M:
    arr[arr_idx] = B[b_idx]
    arr_idx += 1
    b_idx += 1

print(*arr)