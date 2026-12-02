import sys

input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
paper = [[0] * 100 for _ in range(100)]
for i in range(N):
    a = list(map(int, input().split()))
    for i in range(10):
        for j in range(10):
            paper[a[0]+i][a[1]+j] = 1

ans = 0
for i in range(100):
    for j in range(100):
        if paper[i][j] == 1:
            ans += 1
print(str(ans))