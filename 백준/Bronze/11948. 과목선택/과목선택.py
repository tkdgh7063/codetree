import sys
input = sys.stdin.readline
print = sys.stdout.write

arr1 = [None] * 4
arr2 = [None] * 2
for i in range(4):
    arr1[i] = int(input())
for i in range(2):
    arr2[i] = int(input())
m = min(arr1)
s = sum(arr1) - m + max(arr2)
print(str(s))