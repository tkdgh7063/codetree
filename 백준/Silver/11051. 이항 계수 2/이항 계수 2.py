import sys

input = sys.stdin.readline


def solve():
    N, K = map(int, input().split())

    K = min(K, N - K)

    answer = 1
    for _ in range(K):
        answer *= N
        N -= 1

    for _ in range(K):
        answer //= K
        K -= 1

    MOD = 10_007
    print(answer % MOD)


if __name__ == "__main__":
    solve()
