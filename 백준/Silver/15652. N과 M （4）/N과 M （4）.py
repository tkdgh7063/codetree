import sys

input = sys.stdin.readline


def solve():
    N, M = map(int, input().split())

    # N개의 자연수 중 M개 선택
    # 같은 수 여러 번 선택 가능
    # 비내림차순
    selected = []

    def backtracking(curr):
        if len(selected) == M:
            print(*selected)
            return

        for i in range(curr, N + 1):
            selected.append(i)
            backtracking(i)
            selected.pop()

    backtracking(1)


if __name__ == "__main__":
    solve()
