import sys
from collections import deque
N = int(sys.stdin.readline())
num = deque()
for _ in range(N):
    num.append(int(sys.stdin.readline()))
num = sorted(num)
for i in num:
    sys.stdout.write(str(i)+"\n")