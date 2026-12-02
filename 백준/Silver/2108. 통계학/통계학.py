import sys
from collections import Counter

N = int(sys.stdin.readline())
arr = [None] * N
for i in range(N):
    num = int(sys.stdin.readline())
    arr[i] = num
arr.sort()
sys.stdout.write(str(round(sum(arr) / N + 0.000001))+"\n")
sys.stdout.write(str(arr[N // 2])+"\n")
counter = Counter(arr)
mode = counter.most_common()
# 최빈값 출력
if len(mode) == 1:
    sys.stdout.write(str(mode[0][0])+"\n")
else:
    i = 0
    while i < len(mode) - 1 and mode[i][1] == mode[i+1][1]:
        i += 1
    temp = [mode[j] for j in range(i+1)]
    if len(temp) == 1:
        sys.stdout.write(str(temp[0][0])+"\n")
    else:
        temp.sort()
        sys.stdout.write(str(temp[1][0])+"\n")
sys.stdout.write(str(max(arr) - min(arr))+"\n")