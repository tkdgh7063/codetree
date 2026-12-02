import sys
input = sys.stdin.readline
print = sys.stdout.write

def check(arr):
    length = len(arr)
    first = arr[0][0]
    for i in range(length):
        for j in range(length):
            if arr[i][j] != first:
                offset = length // 2
                check([row[:offset] for row in arr[:offset]])   # 좌상단
                check([row[offset:] for row in arr[:offset]])  # 우상단
                check([row[:offset] for row in arr[offset:]])  # 좌하단
                check([row[offset:] for row in arr[offset:]])  # 우하단
                return
    ans[first] += 1

N = int(input())
arr = [list(map(int, input().split())) for _ in range(N)]
ans = [0, 0]
check(arr)

print(str(ans[0]) + "\n")
print(str(ans[1]) + "\n")