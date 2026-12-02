import sys

N, M = map(int, sys.stdin.readline().split())
setN = set()
setM = set()
for _ in range(N):
    setN.add(sys.stdin.readline().strip())
for _ in range(M):
    setM.add(sys.stdin.readline().strip())
ans = setN.intersection(setM)
ans = sorted(ans)
print(len(ans))
for a in ans:
    print(a)