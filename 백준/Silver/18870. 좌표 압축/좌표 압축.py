import sys

input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
arr = list(map(int, input().split()))
temp = sorted(set(arr))
dict = {value: index for index, value in enumerate(temp)}
print(" ".join(str(dict[num]) for num in arr))