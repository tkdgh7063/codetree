import sys
input = sys.stdin.readline
print = sys.stdout.write

A, B = map(int, input().split())
C = int(input())

if A + B >= 2 * C:
    print(str((A + B) - 2 * C))
else:
    print(str(A+B))