import sys
input = sys.stdin.readline
print = sys.stdout.write

t, i = map(int, input().split())
if i or not 12 <= t <= 16:
    print("280")
elif 12 <= t <= 16 and i == 0:
    print("320")