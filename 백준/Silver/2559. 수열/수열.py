import sys

N, K = map(int, sys.stdin.readline().split())
arr = list(map(int, sys.stdin.readline().split()))

left = 0
right = K
s = sum(arr[:right])
max_sum = s
while right < N:
    max_sum = max_sum - arr[left] + arr[right]
    if max_sum > s:
        s = max_sum
    left, right = left+1, right+1
print(s)