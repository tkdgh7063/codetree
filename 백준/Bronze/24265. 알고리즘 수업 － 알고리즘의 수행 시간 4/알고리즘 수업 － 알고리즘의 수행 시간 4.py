import sys

input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
print(str(N * (N-1) // 2) + "\n")
print("2\n")