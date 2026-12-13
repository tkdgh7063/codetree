import sys
from collections import deque

input = sys.stdin.readline


def solve():
    # 전체 층, 현재 층, 목표 층, 위로, 아래로
    F, S, G, U, D = map(int, input().split())

    visited = [-1] * (F + 1)

    def bfs(start):
        queue = deque()

        queue.append((start, 0))
        visited[start] = 0

        while queue:
            curr, move = queue.popleft()

            if curr == G:
                return

            next_moves = [curr + U, curr - D]
            for next_move in next_moves:
                if next_move > 0 and next_move <= F and visited[next_move] == -1:
                    visited[next_move] = move + 1
                    queue.append((next_move, move + 1))

        return

    bfs(S)
    answer = visited[G]
    if answer == -1:
        print("use the stairs")
    else:
        print(answer)


if __name__ == "__main__":
    solve()
