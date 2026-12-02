import sys
N, M = map(int, sys.stdin.readline().split())
a = sorted(list(map(int, sys.stdin.readline().split())), reverse=True)
res = 0
for i in range(N):
    for j in range(i+1, N):
        for k in range(j+1, N):
            r = sum([a[i], a[j], a[k]])
            if r <= M:
                if res < r: res = r
                break
print(res)