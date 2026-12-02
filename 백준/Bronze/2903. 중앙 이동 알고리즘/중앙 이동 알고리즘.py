import sys
a = 2
for _ in range(int(sys.stdin.readline())):
    a += a - 1
print(a*a)