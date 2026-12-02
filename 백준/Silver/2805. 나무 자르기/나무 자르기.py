import sys
input = sys.stdin.readline
print = sys.stdout.write

N, M = map(int, input().split())
tree = list(map(int, input().split()))

start = 1
end = max(tree)
ans = 0
while (start <= end):
    mid = (start + end) // 2
    length = sum(t - mid for t in tree if t > mid)
    if length >= M:
        ans = mid
        start = mid + 1
    else:
        end = mid - 1
print(str(ans))