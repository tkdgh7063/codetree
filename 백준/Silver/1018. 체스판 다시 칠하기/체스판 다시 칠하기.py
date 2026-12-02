import sys
N, M = map(int, sys.stdin.readline().split())
a = list()
C = 64
for _ in range(N):
    a.append(sys.stdin.readline().strip())
for row in range(N-7):
    for col in range(M-7):
        c = 0
        t = a[row][col]
        for i in range(8):
            for j in range(8):
                if i % 2 == 0:
                    if j % 2 == 0:
                        if a[row+i][col+j] != t:
                            c += 1
                    else:
                        if a[row+i][col+j] == t:
                            c += 1
                else:
                    if j % 2 == 1:
                        if a[row+i][col+j] != t:
                            c += 1
                    else:
                        if a[row+i][col+j] == t:
                            c += 1
        c = 64 - c if c > 32 else c
        if c < C:
            C = c
print(C)