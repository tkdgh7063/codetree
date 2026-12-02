import sys
input = sys.stdin.readline
# print = sys.stdout.write

N = int(input())
for i in range(1, N+1):
    print(i, end=" ")
    if i % 6 == 0 and i != N:
        print("Go!", end=" ")
print("Go!")