import sys
from collections import Counter
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
arr = list(map(int, input().split()))
counter = Counter(arr)
M = int(input())
search = list(map(int, input().split()))
for i in range(M):
    if i == M-1:
        print(str(counter[search[i]]))
    else:
        print(str(counter[search[i]])+" ")