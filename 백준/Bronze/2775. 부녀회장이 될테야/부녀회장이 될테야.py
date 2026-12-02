import sys
for _ in range(int(sys.stdin.readline()[:-1])):
    k = int(sys.stdin.readline()[:-1])
    n = int(sys.stdin.readline()[:-1])
    if k == 0:
        print(n+1)
        continue
    a = [[i for i in range(1, n+1)]]
    for i in range(1, k+1):
        b = [1]
        for j in range(1, n):
            b.append(a[i-1][j] + b[j-1])
        a.append(b)
    print(a[k][n-1])