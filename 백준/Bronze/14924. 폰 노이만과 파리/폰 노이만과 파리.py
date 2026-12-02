import sys
input = sys.stdin.readline
print = sys.stdout.write

S, T, D = map(int, input().split())
print(str(D // (S * 2) * T))