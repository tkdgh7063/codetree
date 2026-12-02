import sys
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
for i in range(N):
    print(" " * i)
    print("*" * (N- i) + "\n")