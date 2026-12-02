import sys
from collections import deque

input = sys.stdin.readline

def solve():
    N, K = map(int, input().split())
    
    dist = [float('inf')] * 100_001
    
    def bfs(start):
        queue = deque()
        
        queue.append((start, 0))
        dist[start] = 0
        
        while queue:
            curr, move = queue.popleft()
            
            if move > dist[curr]:
                continue
            
            if curr == K:
                print(move)
                return
            
            n = 2 * curr
            if 0 <= n <= 100_000 and dist[n] > move:
                    dist[n] = move
                    queue.appendleft((n, move))
            
            nexts = [curr-1, curr+1]
            
            for n in nexts:
                if 0 <= n <= 100_000 and dist[n] > move + 1:
                    dist[n] = move + 1
                    queue.append((n, move+1))

    bfs(N)
    
    return

if __name__ == "__main__":
    solve()