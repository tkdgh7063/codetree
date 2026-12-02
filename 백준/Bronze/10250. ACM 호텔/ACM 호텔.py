import sys
T = int(sys.stdin.readline())
for _ in range(T):
    H, W, N = map(int, sys.stdin.readline().split())
    # 층수는 높이로 나눈 나머지
    # 호수는 높이로 나눈 몫
    if N % H != 0:
        a, b = N % H, N // H + 1
    else:
        a,b = H, N // H
    print(f"{a}{b:02}")