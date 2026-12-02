import sys
N = int(sys.stdin.readline())
a = list()
for _ in range(N):
    a.append(list(map(int, sys.stdin.readline().split())))
for i in range(N):
    r = 0
    for j in range(N):
        if i == j:
            continue
        if a[i][0] < a[j][0] and a[i][1] < a[j][1]:
            r += 1
    sys.stdout.write(str(r+1)+" ")