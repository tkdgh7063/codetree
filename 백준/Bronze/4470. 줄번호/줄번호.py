import sys
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
for i in range(N):
    S = input()
    print(str(i+1)+". "+S)