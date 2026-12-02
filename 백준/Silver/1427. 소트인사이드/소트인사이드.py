import sys

input = sys.stdin.readline
#print = sys.stdout.write

arr = sorted(list(map(int, input().rstrip())), reverse = True)
print("".join(list(map(str, arr))))