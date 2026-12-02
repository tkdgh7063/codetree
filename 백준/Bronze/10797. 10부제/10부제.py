import sys
input = sys.stdin.readline
print = sys.stdout.write

N = input()[:-1]
l = input().split()
print(str(l.count(N)))