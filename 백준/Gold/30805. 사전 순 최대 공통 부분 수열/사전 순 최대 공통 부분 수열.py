import sys

input = sys.stdin.readline


def solve():
    N = int(input())
    first_seq = list(map(int, input().split()))
    M = int(input())
    second_seq = list(map(int, input().split()))

    answer = []
    first = 0
    second = 0
    while first < N and second < M:
        num = -1
        best_first = first
        best_second = second
        for fir_idx, fir_val in enumerate(first_seq[first:], first):
            for sec_idx, sec_val in enumerate(second_seq[second:], second):
                if fir_val == sec_val:
                    if num < fir_val:
                        num = fir_val
                        best_first = fir_idx
                        best_second = sec_idx
                    break
        if num == -1:
            break
        first = best_first + 1
        second = best_second + 1
        answer.append(num)

    print(len(answer))
    print(*answer)


if __name__ == "__main__":
    solve()
