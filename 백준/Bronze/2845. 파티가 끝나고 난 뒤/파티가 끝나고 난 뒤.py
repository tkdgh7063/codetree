import sys
input = sys.stdin.readline
print = sys.stdout.write

L, P = map(int, input().split())
N = list(map(int, input().split()))
p = L * P
for n in N[:-1]:
    print(str(n-p) + " ")
print(str(N[-1]-p))