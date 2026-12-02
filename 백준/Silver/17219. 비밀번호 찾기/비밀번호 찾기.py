import sys

N, M = map(int, sys.stdin.readline().split())
pw_dict = {}

for _ in range(N):
    site, pw = sys.stdin.readline().split()
    pw_dict[site] = pw

for _ in range(M):
    sys.stdout.write(pw_dict[sys.stdin.readline()[:-1]]+"\n")