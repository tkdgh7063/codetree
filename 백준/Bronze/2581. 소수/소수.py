import sys
M = int(sys.stdin.readline())
N = int(sys.stdin.readline())
a = list()
def is_prime(n):
    if n == 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

for i in range(M, N+1):
    if i == 1:
        continue
    if is_prime(i):
        a.append(i)
if a:
    print(sum(a))
    print(a[0])
else:
    print(-1)