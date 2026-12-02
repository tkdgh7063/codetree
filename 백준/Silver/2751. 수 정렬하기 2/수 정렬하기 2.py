import sys
N = int(sys.stdin.readline())
a = list()
for _ in range(N):
    a.append(int(sys.stdin.readline()))
a = sorted(a)
for i in range(N):
    sys.stdout.write(str(a[i])+'\n')