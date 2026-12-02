import sys

N = int(sys.stdin.readline())
P = list(map(int, sys.stdin.readline().split()))
P.sort()
t = 0
for i in range(N):
    t += P[i] * (N-i)
sys.stdout.write(str(t))