import sys
a = [0] * 10
I = [int(sys.stdin.readline()) for _ in range(3)]
res = 1
for i in I:
    res *= i
for i in str(res):
    a[int(i)] += 1
print(*a, sep="\n")