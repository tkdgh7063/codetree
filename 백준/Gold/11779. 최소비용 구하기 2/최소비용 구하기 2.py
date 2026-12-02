import sys
import heapq

input = sys.stdin.readline

def solve():
    # A에서 B로 가는 최소비용, 경로 출력
    N = int(input()) # 도시 개수
    M = int(input()) # 버스 개수
    bus = [tuple(map(int, input().split())) for _ in range(M)]
    A, B = map(lambda x: int(x) - 1, input().split())
    
    graph = {i: [] for i in range(N)} # 마을 노선
    for u, v, w in bus:
        u -= 1
        v -= 1
        
        graph[u].append((v, w))
    
    dist = [float('inf')] * N # 각 마을까지의 거리
    prev = [-1] * N # 이전 노드를 저장하기 위한 배열
    queue = [] # 힙
    
    heapq.heappush(queue, (0, A))
    dist[A] = 0
    
    while queue:
        curr_dist, curr = heapq.heappop(queue)
        
        if dist[curr] < curr_dist:
            continue
        
        for next_node, weight in graph[curr]:
            new_dist = curr_dist + weight
            if new_dist < dist[next_node]:
                dist[next_node] = new_dist
                prev[next_node] = curr
                heapq.heappush(queue, (new_dist, next_node))
    
    # 최소 비용, 최소 비용 경로의 도시 개수, 최소 비용 경로 출력
    min_cost = dist[B]
    city_count = 0
    min_path = []
    
    curr = B
    while curr != -1:
        city_count += 1
        min_path.append(curr + 1)
        
        curr = prev[curr]
    
    print(min_cost)
    print(city_count)
    print(*min_path[::-1])
    
    return

if __name__ == "__main__":
    solve()