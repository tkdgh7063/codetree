import sys
input = sys.stdin.readline
# print = sys.stdout.write

a, b = map(int, input().split())
if a < b:
    print(-1)
else:
    if (a + b) % 2 == 0 and (a - b) % 2 == 0:
        x = (a+b) // 2
        y = (a-b) // 2
        print(x, y)
    else:
        print(-1)