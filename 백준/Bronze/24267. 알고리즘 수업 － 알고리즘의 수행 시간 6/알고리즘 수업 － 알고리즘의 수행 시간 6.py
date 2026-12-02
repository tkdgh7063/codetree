import sys

input = sys.stdin.readline
print = sys.stdout.write

n = int(input())
print(str(n*(n-1)*(n-2) // 6) + "\n")
print("3\n")