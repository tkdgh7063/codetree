import sys
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
print("Gnomes:\n")
for _ in range(N):
    s = list(map(int, input().split()))
    if s[0] <= s[1] <= s[2] or s[0] >= s[1] >= s[2]:
        print("Ordered\n")
    else:
        print("Unordered\n")