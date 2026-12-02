N, M = map(int, input().split())
a = [0] * N
for i in range(1, N+1):
    a[i-1] = i
for _ in range(M):
    i, j = map(lambda x: int(x)-1, input().split())
    a[i], a[j] = a[j], a[i]
for i in a:
    print(i, end=" ")