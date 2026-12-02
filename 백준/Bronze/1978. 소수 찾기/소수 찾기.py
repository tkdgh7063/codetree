import sys
N = int(sys.stdin.readline())
a = list(map(int, sys.stdin.readline().split()))
c = len(a)

for i in a:
    if i == 1:
        c -= 1
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            c -= 1
            break
print(c)