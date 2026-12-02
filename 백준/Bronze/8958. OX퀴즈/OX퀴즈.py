import sys
N = int(sys.stdin.readline())
for _ in range(N):
    T = sys.stdin.readline()
    s, a = 0, 1
    for i in T:
        if i == "O":
            s += a
            a += 1
        else:
            a = 1
    print(s)