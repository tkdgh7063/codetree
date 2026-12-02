import sys
input = sys.stdin.readline
print = sys.stdout.write

S = sum(list(map(int, input().split())))
T = sum(list(map(int, input().split())))
if S >= T:
    print(str(S))
else:
    print(str(T))