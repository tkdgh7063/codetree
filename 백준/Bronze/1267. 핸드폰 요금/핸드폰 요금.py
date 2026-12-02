import sys
input = sys.stdin.readline
# print = sys.stdout.write

int(input())
s = list(map(int, input().split()))
a, b = 0, 0
for i in s:
    a += (i // 30) * 10 + 10
    b += (i // 60) * 15 + 15
if a > b:
    print("M " + str(b))
elif a == b:
    print("Y M " + str(a))
else:
    print("Y " + str(a))