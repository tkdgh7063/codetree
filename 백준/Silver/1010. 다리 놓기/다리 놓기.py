import sys
input = sys.stdin.readline
print = sys.stdout.write

def sol(m, n):
    # mCn
    ans = 1
    for i in range(n):
        ans *= m-i
    for i in range(n, 1, -1):
        ans //= i
    return ans

T = int(input())
for _ in range(T):
    N, M = map(int, input().split())
    # mCn
    if N > M / 2:
        N = M - N
    ans = sol(M, N)
    print(str(ans)+"\n")