import heapq
import sys
from collections import defaultdict

input = sys.stdin.readline


def solve():
    # 이중 우선순위 큐
    # 전형적인 우선순위 큐와 같음
    # 데이터를 삭제할 때 연산 명령에 따라 우선순위가 가장 높은 데이터 혹은 가장 낮은 데이터 중 하나를 삭제
    # 일련의 연산을 진행할 때 최종적으로 저장된 데이터 중 최댓값, 최솟값을 공백으로 구분 출력

    # 연산 I(삽입), D(삭제)
    # I n = 정수 n을 삽입
    # D 1 = 최댓값을 삭제
    # D -1 = 최솟값을 삭제
    # 삭제 시 동일한 값이 2개 이상이면 하나만 삭제
    # 큐가 비어있다면 삭제 연산 무시

    def print_answer(k):
        max_heap = []
        min_heap = []
        counter = defaultdict(int)
        size = 0

        for _ in range(k):
            op, num = input().split()
            num = int(num)

            if op == "I":
                # 삽입
                heapq.heappush(max_heap, -num)
                heapq.heappush(min_heap, num)
                counter[num] += 1
                size += 1
            else:
                if num == 1:
                    # 최댓값 삭제
                    while max_heap:
                        value = -heapq.heappop(max_heap)
                        if counter[value] > 0:
                            counter[value] -= 1
                            size -= 1
                            break
                elif num == -1:
                    # 최솟값 삭제
                    while min_heap:
                        value = heapq.heappop(min_heap)
                        if counter[value] > 0:
                            counter[value] -= 1
                            size -= 1
                            break

        if size == 0:
            print("EMPTY")
            return

        answer = []
        while True:
            max_num = -heapq.heappop(max_heap)
            if counter[max_num] > 0:
                answer.append(max_num)
                break

        while True:
            min_num = heapq.heappop(min_heap)
            if counter[min_num] > 0:
                answer.append(min_num)
                break

        print(*answer, sep=" ")

    T = int(input())
    for _ in range(T):
        k = int(input())
        print_answer(k)


if __name__ == "__main__":
    solve()
