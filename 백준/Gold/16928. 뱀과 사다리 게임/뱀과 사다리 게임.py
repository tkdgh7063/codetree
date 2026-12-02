import sys
import heapq

input = sys.stdin.readline

def solve():
    # 100칸 보드판(1~100)
    # 주사위 눈만큼 이동, 100칸을 넘기면 이동 불가
    # 도착칸
        # 사다리면 타고 위로 이동(큰 칸으로 이동)
        # 뱀이면 따라서 아래로 이동(작은 칸으로 이동)
    # 100번칸에 도착하귀 위한 주사위 횟수의 최솟값
    N, M = map(int, input().split())
    teleport = dict()
    for _ in range(N + M):
        x, y = map(int, input().split())
        teleport[x] = y
    
    dist = [float('inf')] * 101
    
    def dijkstra(start):
        queue = []
        
        heapq.heappush(queue, (0, start))
        dist[start] = 0
        
        while queue:
            move, curr = heapq.heappop(queue)
            
            if move > dist[curr]:
                continue
            
            for i in range(1, 7):
                next_num = curr + i
                
                if next_num in teleport:
                    next_pos = teleport[next_num]
                else:
                    next_pos = next_num
                
                new_move = move + 1
                if next_pos <= 100 and new_move < dist[next_pos]:
                    dist[next_pos] = new_move
                    heapq.heappush(queue, (new_move, next_pos))
        
    dijkstra(1)
    
    print(dist[100])
    
    return

if __name__ == "__main__":
    solve()