a = list()
M, row, col = 0, 0, 0
for _ in range(9):
    a.append(list(map(int, input().split())))
for i in range(9):
    for j in range(9):
        if a[i][j] > M:
            M = a[i][j]
            row = i
            col = j
print(M)
print(row+1, col+1)