import sys
from collections import Counter

N, M = map(int, sys.stdin.readline().split())
nums = list(map(int, sys.stdin.readline().split()))

M_arr = [0] * (N+1)
cur_sum = 0
for i in range(N):
    cur_sum += nums[i]
    M_arr[i+1] = cur_sum % M

M_count = Counter(M_arr)
answer = 0

for n in M_count.values():
    if n >= 2:
        answer += (n * (n-1)) // 2

print(answer)