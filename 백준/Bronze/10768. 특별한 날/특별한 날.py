import sys
input = sys.stdin.readline
print = sys.stdout.write

month = int(input())
day = int(input())

res = (month - 1) * 30 + day

if res == 48:
    print("Special")
elif res > 48:
    print("After")
else:
    print("Before")