import sys
from collections import deque

a = deque()
N = int(sys.stdin.readline())
n = round(N * 0.15 + 0.0000001)
for _ in range(N):
    a.append(int(sys.stdin.readline()))
a = deque(sorted(a))
for _ in range(n):
    a.popleft()
    a.pop()
if len(a):
    sys.stdout.write(str(round(sum(a) / len(a) + 0.0000001))+'\n')
else:
    sys.stdout.write("0\n")