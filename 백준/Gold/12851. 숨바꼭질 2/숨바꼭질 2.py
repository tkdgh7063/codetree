import sys
from collections import deque

input = sys.stdin.readline

def solve():
    N, K = map(int, input().split())
    dist = dict()
    count = dict()
    
    def bfs(n):
        queue = deque()
        
        queue.append((n, 0))
        dist[n] = 0
        count[n] = 1
        
        while queue:
            curr, move = queue.popleft()
            
            if curr == K:
                break
            
            next_nums = [curr - 1, curr + 1, 2 * curr]
            for next_num in next_nums:
                if next_num < 0 or next_num > 100_000:
                    continue
                
                if next_num not in dist:
                    # 처음 발견
                    dist[next_num] = move + 1
                    count[next_num] = count[curr]
                    queue.append((next_num, move + 1))
                elif dist[next_num] == move + 1:
                    # 기존 최단 거리와 같은 경우
                    count[next_num] += count[curr]
    
    bfs(N)
    print(dist[K])
    print(count[K])

if __name__ == "__main__":
    solve()