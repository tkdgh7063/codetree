import sys
input = sys.stdin.readline
print = sys.stdout.write
sys.setrecursionlimit(10**6)

def dfs(x, y):
    if x < 0 or x >= N or y < 0 or y >= M:
        return
    
    if arr[x][y] == 1:
        arr[x][y] = 0
    else:
        return
    
    dfs(x, y-1)
    dfs(x, y+1)
    dfs(x-1, y)
    dfs(x+1, y)

T = int(input())
for _ in range(T):
    ans = 0
    M, N, K = map(int, input().split())
    arr = [[0] * M for _ in range(N)]
    for _ in range(K):
        X, Y = map(int, input().split())
        arr[Y][X] = 1
    for i in range(N):
        for j in range(M):
            if arr[i][j] == 1:
                dfs(i, j)
                ans += 1
    print(str(ans) + "\n")