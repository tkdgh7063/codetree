import sys
from collections import deque

input = sys.stdin.readline

def solve():
    # 보조 PD가 가져온 순서 조건에 맞도록 모든 가수 출연 순서 출력
    # 불가능하다면 0 출력
    
    N, M = map(int, input().split())
    
    # 가수 0~N-1까지 번호. 출력 시 +1
    graph = [[0] * N for _ in range(N)]
    orders = [0] * N
    
    for _ in range(M):
        singers = tuple(map(lambda x: int(x) - 1, input().split()[1:]))
        
        for idx, val in enumerate(singers[:-1]):
            element = singers[idx+1]
            if graph[val][element] == 0:
                graph[val][element] = 1
                orders[element] += 1
    
    queue = deque()
    answer = []
    
    # 진입 차수가 0인 정점을 큐에 삽입
    for i in range(N):
        if orders[i] == 0:
            queue.append(i)
    
    # 모든 가수가 처리될 때까지 반복
    while queue:
        # 큐에서 가수를 꺼내 정답에 추가
        next_singer = queue.popleft()
        answer.append(next_singer + 1)
    
        # 해당 가수에서 나가는 간선 제거
        for i in range(N):
            if graph[next_singer][i] == 1:
                graph[next_singer][i] = 0
                orders[i] -= 1
                
                if orders[i] == 0:
                    queue.append(i)
    
    if len(answer) != N:
        print(0)
    else:
        print(*answer, sep="\n")
    
    return

if __name__ == "__main__":
    solve()