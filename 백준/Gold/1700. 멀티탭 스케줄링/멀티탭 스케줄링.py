import sys
from collections import Counter

input = sys.stdin.readline


def solve():
    N, K = map(int, input().split())  # 구멍, 총 사용 횟수
    if N >= K:
        print(0)
        return

    items = list(map(lambda x: int(x) - 1, input().split()))

    counter = Counter(items)
    multitap = set()
    answer = 0

    for idx, item in enumerate(items):
        if item in multitap or len(multitap) < N:
            multitap.add(item)
            counter[item] -= 1
            continue

        next_idx = -1
        plug_removed = -1
        for plug in multitap:
            if counter[plug] == 0:
                # 다음 번 사용이 없는 플러그를 빼자
                plug_removed = plug
                break
            else:
                # 다음 번 사용이 가장 먼 플러그를 빼자
                next_remove_idx = items.index(plug, idx + 1)
                if next_remove_idx > next_idx:
                    next_idx = next_remove_idx
                    plug_removed = plug

        multitap.remove(plug_removed)
        multitap.add(item)
        counter[item] -= 1
        answer += 1

    print(answer)

    return


if __name__ == "__main__":
    solve()
