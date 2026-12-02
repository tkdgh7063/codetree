import sys

input = sys.stdin.readline


def solve():
    N, M = map(int, input().split())
    numbers = list(map(int, input().split()))

    numbers.sort()

    # N개의 자연수 중 M개 선택
    selected = []
    visited = [False] * N

    def backtracking():
        if len(selected) == M:
            print(*selected)
            return

        for i in range(N):
            if not visited[i]:
                visited[i] = True
                selected.append(numbers[i])
                backtracking()
                selected.pop()
                visited[i] = False

    backtracking()


if __name__ == "__main__":
    solve()
