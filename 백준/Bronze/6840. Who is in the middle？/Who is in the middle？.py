import sys
input = sys.stdin.readline
print = sys.stdout.write

arr = [None] * 3
for i in range(3):
    arr[i] = int(input())
if arr[0] <= arr[1]:
    if arr[1] <= arr[2]:
        print(str(arr[1]))
    else:
        if arr[0] <= arr[2]:
            print(str(arr[2]))
        else:
            print(str(arr[0]))
else:
    if arr[0] <= arr[2]:
        print(str(arr[0]))
    else:
        if arr[1] <= arr[2]:
            print(str(arr[2]))
        else:
            print(str(arr[1]))