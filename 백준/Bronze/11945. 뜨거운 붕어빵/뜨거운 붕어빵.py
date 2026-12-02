import sys
input = sys.stdin.readline
print = sys.stdout.write

N, M = map(int, input().split())
arr = list()
for _ in range(N):
    arr.append(input().strip())
for a in arr:
    print(a[::-1]+"\n")