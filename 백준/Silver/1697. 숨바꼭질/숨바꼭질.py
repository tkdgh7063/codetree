import sys
from collections import deque

input = sys.stdin.readline
print = sys.stdout.write
sys.setrecursionlimit(10 ** 6)

def bfs(n, k):
    queue = deque([n])
    
    visited = set()
    visited.add(n)
    
    ans = 0
    while queue:
        for _ in range(len(queue)):
            cur = queue.popleft()
            
            if cur == k:
                return ans
            for i in [cur+1, cur-1, 2*cur]:
                if 0 <= i <= 100000 and i not in visited:
                    visited.add(i)
                    queue.append(i)
        ans += 1

N, K = map(int, input().split())
ans = bfs(N, K)
print(str(ans))