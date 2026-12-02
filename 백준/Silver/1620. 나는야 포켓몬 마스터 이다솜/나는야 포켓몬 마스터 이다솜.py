import sys

N, M = map(int, sys.stdin.readline().split())
name_dict = {}
num_dict = {}
for i in range(N):
    name = sys.stdin.readline().strip()
    name_dict[name] = str(i+1)
    num_dict[str(i+1)] = name
for i in range(M):
    q = sys.stdin.readline().strip()
    if q.isdigit():
        # 숫자
        sys.stdout.write(num_dict[q]+"\n")
    else:
        # 문자
        sys.stdout.write(name_dict[q]+"\n")