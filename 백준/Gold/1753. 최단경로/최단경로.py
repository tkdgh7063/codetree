import sys
import heapq

input = sys.stdin.readline
INF = sys.maxsize

V, E = map(int, input().split())
K = int(input())

# 그래프 생성
graph = [[] for _ in range(V+1)]
for _ in range(E):
    u, v, w = map(int, input().split())
    graph[u].append((w, v))


def solve(start):
    dist = [INF] * (V+1)
    dist[start] = 0
    pq = [(0, start)]
    
    while pq:
        d, cur = heapq.heappop(pq)
        
        if dist[cur] < d:
            continue
        
        for weight, nxt in graph[cur]:
            cost = d + weight
            if dist[nxt] > cost:
                dist[nxt] = cost
                heapq.heappush(pq, (cost, nxt))
    
    return dist

dist = solve(K)
for i in range(1, V+1):
    if dist[i] == INF:
        print('INF')
    else:
        print(dist[i])