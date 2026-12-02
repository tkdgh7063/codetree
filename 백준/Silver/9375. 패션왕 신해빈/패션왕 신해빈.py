import sys

T = int(sys.stdin.readline())
for _ in range(T):
    F = {}
    for _ in range(int(sys.stdin.readline())):
        n, k = sys.stdin.readline().split()
        if k in F:
            F[k] += 1
        else:
            F[k] = 2
    f = 1
    for v in F.values():
        f *= v
    sys.stdout.write(str(f-1)+"\n")