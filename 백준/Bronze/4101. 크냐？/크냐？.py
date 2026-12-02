import sys
while True:
    a = list(map(int, sys.stdin.readline().split()))
    if a == [0, 0]: break
    if a[0] > a[1]:
        print("Yes")
    else:
        print("No")