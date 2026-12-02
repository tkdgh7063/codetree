import sys
input = sys.stdin.readline
# print = sys.stdout.write

L = int(input())
A = int(input())
B = int(input())
C = int(input())
D = int(input())
a = A // C + (A % C != 0)
b = B // D + (B % D != 0)
print(L - max(a, b))