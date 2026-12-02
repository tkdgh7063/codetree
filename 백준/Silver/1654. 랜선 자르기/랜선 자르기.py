import sys
input = sys.stdin.readline
print = sys.stdout.write

K, N = map(int, input().split())
cable = [int(input()) for _ in range(K)]

start = 1
end = max(cable)
ans = 0
while(start <= end):
    num = 0
    mid = (start+end) // 2
    for c in cable:
        num += c // mid
    if num >= N:
        ans = mid
        start = mid + 1
    else:
        end = mid - 1
print(str(ans))