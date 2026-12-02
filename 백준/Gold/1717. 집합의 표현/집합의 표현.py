import sys

input = sys.stdin.readline


def solve():
    N, M = map(int, input().split())

    parents = [i for i in range(N + 1)]
    depth = [1] * (N + 1)

    def find(a):
        if parents[a] == a:
            return a

        parents[a] = find(parents[a])
        return parents[a]

    def union(a, b):
        root_a = find(a)
        root_b = find(b)
        if root_a != root_b:
            if depth[root_a] < depth[root_b]:
                root_a, root_b = root_b, root_a

            parents[root_b] = root_a
            depth[root_a] += depth[root_b]

    for _ in range(M):
        op, a, b = map(int, input().split())

        # 0, a, b = a, b 집합을 합침
        # 1, a, b = a, b 집합이 같은 집합인지 확인

        if op == 0:
            # 합침
            union(a, b)
        else:
            # 같은 집합인지 확인
            root_a = find(a)
            root_b = find(b)
            if root_a == root_b:
                print("YES")
            else:
                print("NO")


if __name__ == "__main__":
    solve()
