import sys
N, K = map(int, sys.stdin.readline().split())
p = list(range(1, N+1))
id = 0
res = []
while p:
    id += K - 1
    if id >= len(p):
        id %= len(p)
    res.append(str(p.pop(id)))
print("<", ", ".join(res), ">", sep="")