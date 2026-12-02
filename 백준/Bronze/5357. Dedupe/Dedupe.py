import sys
input = sys.stdin.readline
# print = sys.stdout.write

N = int(input())
for _ in range(N):
    s = input().strip()
    temp = None
    for a in s:
        if temp != a:
            temp = a
            print(temp, end="")
    print()