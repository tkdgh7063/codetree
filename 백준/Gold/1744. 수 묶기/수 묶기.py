import heapq
import sys

input = sys.stdin.readline


def solve():
    N = int(input())
    positive = []
    negative = []
    one_count = 0
    zero_count = 0

    for _ in range(N):
        num = int(input())

        if num > 1:
            heapq.heappush(positive, -num)
        elif num == 1:
            one_count += 1
        elif num == 0:
            zero_count += 1
        else:
            heapq.heappush(negative, num)

    answer = 0

    while len(negative) >= 2:
        n1 = heapq.heappop(negative)
        n2 = heapq.heappop(negative)
        answer += n1 * n2

    if len(negative) == 1 and zero_count > 0:
        heapq.heappop(negative)

    if len(negative) > 0:
        n1 = heapq.heappop(negative)
        answer += n1

    while len(positive) >= 2:
        p1 = -heapq.heappop(positive)
        p2 = -heapq.heappop(positive)
        answer += p1 * p2

    if len(positive) > 0:
        answer += -heapq.heappop(positive)

    answer += one_count

    print(answer)

    return


if __name__ == "__main__":
    solve()
