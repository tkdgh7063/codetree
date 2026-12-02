import sys
N, M = map(int, sys.stdin.readline().split())
d = 1
while N > 1 and M > 1:
    flag = False
    for i in range(2, min(N, M)+1):
        if N % i == M % i == 0:
            N //= i
            M //= i
            d *= i
            break
        if i == N or i == M:
            flag = True
    if flag:
        break
print(d)
print(d*N*M)