import sys
input = sys.stdin.readline
print = sys.stdout.write

def sol(n):
    t = [0] * 36
    t[0] = 1
    for j in range(1, n+1):
        res = 0
        for i in range(j):
            res += t[0+i] * t[j-1-i]
        t[j] = res
    return t[n]

n = int(input())
print(str(sol(n)))