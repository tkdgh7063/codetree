import sys

def backtracking(depth):
    if depth == M:
        print(*arr)
        return
    
    for i in range(1, N+1):
        if not visited[i]:
            visited[i] = True
            arr.append(i)
            
            backtracking(depth+1)
            
            arr.pop()
            visited[i] = False

N, M = map(int, sys.stdin.readline().split())
arr = []
visited = [False] * (N+1)
backtracking(0)