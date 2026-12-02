import sys

input = sys.stdin.readline
print = sys.stdout.write

def solve(n):
    arr = [None] * (n + 1)
    arr[0], arr[1] = 0, 1
    for i in range(2, n + 1):
        arr[i] = arr[i-1] + arr[i-2]
    return arr[n]

print(str(solve(int(input()))))