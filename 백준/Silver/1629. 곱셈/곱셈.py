import sys

input = sys.stdin.readline


def solve():
    A, B, C = map(int, input().split())

    # 지수 B가 짝수일 때
    # A^B = (A^(B/2))^2

    # 지수 B가 홀수일 때
    # A^B = A * (A^(B-1/2))^2

    def get_result(A, B, C):
        if B == 0:
            return 1

        if B % 2 == 0:
            # 지수가 짝수
            res = ((get_result(A, B // 2, C) % C) ** 2) % C
        else:
            # 지수가 홀수
            res = (A % C) * (((get_result(A, (B - 1) // 2, C) % C) ** 2) % C)

        return res % C

    answer = get_result(A, B, C)
    print(answer)


if __name__ == "__main__":
    solve()
