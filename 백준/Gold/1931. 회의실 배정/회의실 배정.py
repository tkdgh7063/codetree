import sys
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
time = [None] * N
for i in range(N):
    time[i] = tuple(map(int, input().split()))
time = sorted(time, key=lambda x: (x[1], x[0]))
res = 1
cur = time[0]
for t in time[1:]:
    if t[0] >= cur[1]:
        res += 1
        cur = t
print(str(res))