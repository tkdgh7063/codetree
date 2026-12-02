import sys

input = sys.stdin.readline
print = sys.stdout.write
sys.setrecursionlimit(10 ** 6)

def dfs(x, y):
    if x < 0 or x >= N or y < 0 or y >= M or arr[x][y] == 'X' or arr[x][y] == 'V':
        return
    
    global ans
    
    if arr[x][y] == 'P':
        ans += 1
        arr[x][y] = 'V'
    elif arr[x][y] == 'O':
        arr[x][y] = 'V'
    
    dfs(x+1, y)
    dfs(x, y+1)
    dfs(x-1, y)
    dfs(x, y-1)
    return

N, M = map(int, input().split())
arr = [[None] * M for _ in range(N)]
for i in range(N):
    s = input().strip()
    for j in range(M):
        arr[i][j] = s[j]
found = False
for i in range(N):
    for j in range(M):
        if arr[i][j] == 'I':
            pos = [i, j]
            found = True
            break
    if found:
        break
ans = 0
dfs(pos[0], pos[1])
print('TT' if ans == 0 else str(ans))