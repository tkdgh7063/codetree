import sys

N, X = map(int, sys.stdin.readline().split())
visitor = list(map(int, sys.stdin.readline().split()))

cur_sum = sum(visitor[:X])

max_sum = cur_sum
max_day = 1

for i in range(N-X):
    cur_sum -= visitor[i]
    cur_sum += visitor[i+X]
    
    if cur_sum > max_sum:
        max_sum = cur_sum
        max_day = 1
    elif cur_sum == max_sum:
        max_day += 1

if max_sum == 0:
    print("SAD")
else:
    print(max_sum)
    print(max_day)