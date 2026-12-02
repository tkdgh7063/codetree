import sys

input = sys.stdin.readline


def solve():
    T = int(input())

    for _ in range(T):
        N = int(input())
        stickers = [list(map(int, input().split())) for _ in range(2)]

        def get_answer(stickers):
            # 아무 스티커도 고르지 않을 때(0) = 아무거나 선택 가능
            # 위쪽 스티커를 고를 때(1) = 이전 열, 다음 열에서 위쪽 스티커 선택 불가
            # 아래쪽 스티커를 고를 때(2) = 이전 열, 다음 열에서 아래쪽 스티커 선택 불가

            prev = [0, stickers[0][0], stickers[1][0]]

            for i in range(1, N):
                prev = [
                    max(prev[0], prev[1], prev[2]),
                    max(prev[0], prev[2]) + stickers[0][i],
                    max(prev[0], prev[1]) + stickers[1][i],
                ]

            return max(prev)

        print(get_answer(stickers))

    return


if __name__ == "__main__":
    solve()
