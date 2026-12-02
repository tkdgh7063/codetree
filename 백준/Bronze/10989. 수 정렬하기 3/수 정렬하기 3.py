import sys
N = int(input())
b = [0] * 10000
for _ in range(N):
    a = int(sys.stdin.readline()[:-1])
    b[a-1] += 1

for i in range(10000):
    if b[i]:
        while b[i] > 1000:
            print((str(i+1) + '\n') * 1000, end='')
            b[i] -= 1000
        print((str(i+1) + '\n') * b[i], end='')