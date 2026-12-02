import sys
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
M = int(input())
b = list(map(int, input().split()))

ans = abs(100 - N)

for num in range(1000001):
    num = str(num)
    for j in range(len(num)):
        if int(num[j]) in b:
            break
        elif j == len(num) - 1:
            ans = min(ans, abs(int(num) - N) + len(num))
print(str(ans))