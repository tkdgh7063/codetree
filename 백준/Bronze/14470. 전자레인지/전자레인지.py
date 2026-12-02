import sys
input = sys.stdin.readline
print = sys.stdout.write

A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())

if A < 0:
    res = C * abs(A) + B * E + D
    print(str(res))
elif A == 0:
    res = D + E * B
    print(str(res))
else:
    res = E * (B - A)
    print(str(res))