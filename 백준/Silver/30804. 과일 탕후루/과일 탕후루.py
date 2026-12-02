import sys
from collections import defaultdict

input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
arr = list(map(int, input().split()))

count = defaultdict(int)
left = 0
max_length = 0
for right in range(N):
    count[arr[right]] += 1
    
    while len(count) > 2:
        count[arr[left]] -= 1
        if count[arr[left]] == 0:
            del count[arr[left]]
        left += 1
    
    max_length = max(max_length, right - left + 1)
    

print(str(max_length) + "\n")