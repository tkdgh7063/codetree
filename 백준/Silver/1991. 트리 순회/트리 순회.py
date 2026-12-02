import sys

input = sys.stdin.readline


def solve():
    # 트리의 전위, 중위, 후위 순회 결과 출력
    N = int(input())

    # 트리는 항상 A가 루트 노드
    tree_info = {}

    for _ in range(N):
        parent, left, right = input().split()

        tree_info[parent] = (
            None if left == "." else left,
            None if right == "." else right,
        )

    def preorder(curr):
        print(curr, end="")
        if tree_info[curr][0] is not None:
            preorder(tree_info[curr][0])
        if tree_info[curr][1] is not None:
            preorder(tree_info[curr][1])

    def inorder(curr):
        if tree_info[curr][0] is not None:
            inorder(tree_info[curr][0])
        print(curr, end="")
        if tree_info[curr][1] is not None:
            inorder(tree_info[curr][1])

    def postorder(curr):
        if tree_info[curr][0] is not None:
            postorder(tree_info[curr][0])
        if tree_info[curr][1] is not None:
            postorder(tree_info[curr][1])
        print(curr, end="")

    curr = "A"
    preorder(curr)
    print()
    inorder(curr)
    print()
    postorder(curr)


if __name__ == "__main__":
    solve()
