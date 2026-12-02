import sys
N = int(sys.stdin.readline())
i = 2
while N >= i * i:
    if N % i == 0:
        print(i)
        N //= i
    else:
        i += 1
if N != 1:
    print(N)