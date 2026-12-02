import sys
N, K = map(int, sys.stdin.readline().split())
if K == N or K == 0:
    print(1)
else:
    if K > N//2:
        K = N-K
    r = N
    for i in range(1, K):
        r *= N-i
    n = K
    for i in range(1, K):
        n *= K-i
    print(r // n)