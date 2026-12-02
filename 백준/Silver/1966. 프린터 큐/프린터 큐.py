import sys
from collections import deque

T = int(sys.stdin.readline())
for _ in range(T):
    N, M = map(int, sys.stdin.readline().split())
    priorities = list(map(int, sys.stdin.readline().split()))
    queue = deque([(p, i) for i, p in enumerate(priorities)])
    count = 0
    while queue:
        current = queue.popleft()
        
        if any(current[0] < work[0] for work in queue):
            queue.append(current)
        else:
            count += 1
            
            if current[1] == M:
                print(count)
                break