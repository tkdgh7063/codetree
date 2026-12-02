import sys
from collections import defaultdict, deque

input = sys.stdin.readline


def solve():
    # 루트가 1인 트리에서 각 노드의 부모 구하기
    N = int(input())

    tree = defaultdict(list)
    for _ in range(N - 1):
        a, b = map(int, input().split())
        tree[a].append(b)
        tree[b].append(a)

    parent = [-1] * (N + 1)

    def get_parent():
        queue = deque()

        queue.append(1)
        parent[1] = 1

        while queue:
            curr = queue.popleft()

            for child in tree[curr]:
                if parent[child] == -1:
                    parent[child] = curr
                    queue.append(child)

    get_parent()

    for node in range(2, N + 1):
        print(parent[node])

    return


if __name__ == "__main__":
    solve()
