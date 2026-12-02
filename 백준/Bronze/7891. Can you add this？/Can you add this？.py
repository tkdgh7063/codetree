import sys

t = int(sys.stdin.readline())
for _ in range(t):
    x, y = map(int, sys.stdin.readline().split())
    sys.stdout.write(str(sum([x, y]))+"\n")