import sys
input = sys.stdin.readline
print = sys.stdout.write

# P(N) => N+1개의 I, N개의 O
N = int(input())
M = int(input())
S = input()[:-1]
cnt, i, res = 0, 0, 0
while i < (M-1):
    if S[i:i+3] == "IOI":
        i += 2
        cnt += 1
        if cnt == N:
            res += 1
            cnt -= 1
    else:
        i += 1
        cnt = 0
print(str(res))