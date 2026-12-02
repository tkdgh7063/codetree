import sys
input = sys.stdin.readline
print = sys.stdout.write

A, B, C = map(int, input().split())
D = int(input())
A += D // 3600
D %= 3600
B += D // 60
D %= 60
C += D
if C >= 60:
    B += C // 60
    C %= 60
if B >= 60:
    A += B // 60
    B %= 60
print(str(A % 24)+" "+str(B)+" "+str(C))