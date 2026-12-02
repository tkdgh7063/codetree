import sys
input = sys.stdin.readline

S = input()[:-1]
alp = [0] * 26
alpha = "abcdefghijklmnopqrstuvwxyz"
for a in S:
    alp[alpha.index(a)] += 1
print(*alp)