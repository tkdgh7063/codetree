import sys
input = sys.stdin.readline
print = sys.stdout.write

sum = 0
for _ in range(5):
    s = int(input())
    if s < 40:
        sum += 40
    else:
        sum += s
print(str(sum // 5))