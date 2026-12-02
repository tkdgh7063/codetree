import sys

input = sys.stdin.readline
print = sys.stdout.write

a1, a0 = map(int, input().split())
c = int(input())
n = int(input())

if c >= a1 and a1 * n + a0 <= c * n:
    print("1\n")
else:
    print("0\n")