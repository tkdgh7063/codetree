import sys
import heapq

input = sys.stdin.readline

def solve():
    N, K = map(int, input().split())
    jewels = [tuple(map(int, input().split())) for _ in range(N)] # 무게, 가격
    C = [int(input()) for _ in range(K)] # 가방별 최대 무게. 보석은 1개만
    
    # 훔칠 수 있는 보석 가격의 합의 최댓값
    jewels.sort(key=lambda x: (x[0], -x[1]))
    C.sort()
    
    answer = 0
    queue = []
    last_idx = 0
    for i in range(K):
        for j in range(last_idx, N):
            w, v = jewels[j]
            if C[i] < w:
                break
            else:
                heapq.heappush(queue, -v)
                last_idx = j + 1
        
        if queue:
            value = -heapq.heappop(queue)
            answer += value

    print(answer)
    
    return

if __name__ == "__main__":
    solve()