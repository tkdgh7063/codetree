import sys
N = int(sys.stdin.readline())
a = list()
for _ in range(N):
    a.append(sys.stdin.readline().split())
a.sort(key=lambda x: int(x[0]))
for i in range(N):
    sys.stdout.write(a[i][0]+" "+a[i][1]+"\n")