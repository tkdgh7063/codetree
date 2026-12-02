import sys
N, M, B = map(int, sys.stdin.readline().split())
arr = list()
for _ in range(N):
    list(map(lambda x: arr.append(int(x)), sys.stdin.readline().split()))
ans = [512*M*N, None] # time, height
for h in range(max(arr), min(arr)-1, -1):
    block = 0
    temp = 0
    for i in arr:
        dif = i - h
        if dif > 0:
            # 블록을 제거
            block -= dif
            temp += dif * 2
        else:
            # 블록을 설치
            block -= dif
            temp += abs(dif)
    if block > B:
        continue
    else:
        if temp < ans[0]:
            ans = [temp, h]
        else:
            break
sys.stdout.write(str(ans[0]) + " " + str(ans[1]))