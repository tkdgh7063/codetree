import sys

def dfs(row_index):
    global count
    if row_index == N:
        count += 1
        return
    
    for i in range(N):
        if not visited_col[i] and not visited_diag1[row_index + i] and not visited_diag2[row_index - i + N]:
            visited_col[i] = True
            visited_diag1[row_index + i] = True
            visited_diag2[row_index - i + N] = True
            
            dfs(row_index + 1)
            
            visited_col[i] = False
            visited_diag1[row_index + i] = False
            visited_diag2[row_index - i + N] = False

N = int(sys.stdin.readline())
row = [0] * N
visited_col = [False] * N
visited_diag1 = [False] * (2 * N)
visited_diag2 = [False] * (2 * N)
count = 0
dfs(0)
print(count)