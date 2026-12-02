N, M = map(int, input().split())
a = list(range(1, N+1))
for _ in range(M):
    i, j = map(lambda x: int(x)-1, input().split())
    a[i:j+1] = a[i:j+1][::-1]
print(*a)