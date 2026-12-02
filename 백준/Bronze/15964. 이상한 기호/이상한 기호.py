import sys
def calc(a, b):
    return ((a+b)*(a-b))

A, B = map(int, sys.stdin.readline().split())
print(calc(A,B))