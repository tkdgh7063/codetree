import sys

input = sys.stdin.readline


def solve():
    N, M = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(N)]

    # 0은 빈칸, 1은 집, 2는 치킨집
    # 거리 = |행 차이| + |열 차이|
    # 치킨집은 M개만 남기고 치킨 거리의 최솟값
    houses = []
    chickens = []

    # 집, 치킨집 구별
    for i in range(N):
        for j in range(N):
            if grid[i][j] == 1:
                houses.append((i, j))
            elif grid[i][j] == 2:
                chickens.append((i, j))

    # 치킨집 M개 선택
    selected = []
    answer = float("inf")

    def get_chicken_dist():
        total_dist = 0
        for x1, y1 in houses:
            dist = float("inf")
            for x2, y2 in selected:
                dist = min(abs(x1 - x2) + abs(y1 - y2), dist)
            total_dist += dist
        return total_dist

    def backtracking(curr):
        if len(selected) == M:
            nonlocal answer
            total_dist = get_chicken_dist()
            answer = min(total_dist, answer)
            return

        for i in range(curr, len(chickens)):
            selected.append(chickens[i])
            backtracking(i + 1)
            selected.pop()

    backtracking(0)
    print(answer)


if __name__ == "__main__":
    solve()
