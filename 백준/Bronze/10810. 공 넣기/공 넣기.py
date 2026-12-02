N, M = map(int, input().split())
a = [0] * N
for _ in range(M):
    i, j, k = map(int, input().split())
    for i in range(i, j+1):
        a[i-1] = k
for i in a:
    print(i, end=" ")