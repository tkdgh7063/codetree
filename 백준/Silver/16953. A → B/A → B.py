import sys
from collections import deque

input = sys.stdin.readline


def solve():
    # 2를 곱함
    # 1을 수의 가장 오른쪽에 추가
    # 위 연산 2개를 통해 정수 A를 B로 바꾸는데 필요한 연산의 최솟값
    A, B = map(int, input().split())

    def bfs(num):
        queue = deque()
        visited = set()

        queue.append((num, 1))
        visited.add(num)

        while queue:
            curr, count = queue.popleft()

            next_nums = [2 * curr, 10 * curr + 1]

            for next_num in next_nums:
                if next_num == B:
                    return count + 1
                if next_num not in visited and next_num < B:
                    visited.add(next_num)
                    queue.append((next_num, count + 1))

        return -1

    print(bfs(A))


if __name__ == "__main__":
    solve()
