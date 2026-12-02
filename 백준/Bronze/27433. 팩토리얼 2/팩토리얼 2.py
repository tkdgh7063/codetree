import sys
input = sys.stdin.readline
print = sys.stdout.write

n = int(input())
if n == 0:
    print("1")
else:
    res = 1
    for i in range(1, n+1):
        res *= i
    print(str(res))