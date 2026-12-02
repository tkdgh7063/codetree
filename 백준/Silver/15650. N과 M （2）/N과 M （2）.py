import sys

input = sys.stdin.readline


def solve():
    N, M = map(int, input().split())

    # 1부터 N까지 자연수 중에 중복없이 M개를 고른 수열
    # 오름차순으로 선택

    selected = []

    def backtracking(curr, length):
        if length == M:
            print(*selected)
            return

        for i in range(curr, N + 1):
            selected.append(i)
            backtracking(i + 1, length + 1)
            selected.pop()

    backtracking(1, 0)

    return


if __name__ == "__main__":
    solve()
