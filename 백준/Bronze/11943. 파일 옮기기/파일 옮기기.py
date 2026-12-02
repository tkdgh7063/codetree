import sys
input = sys.stdin.readline
print = sys.stdout.write

A, B = map(int, input().split())
C, D = map(int, input().split())

print(str(min([B + C, A + D])))