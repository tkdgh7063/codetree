import sys

input = sys.stdin.readline
print = sys.stdout.write

ans = 1
for _ in range(2):
    ans *= int(input())
print(str(ans)+"\n")