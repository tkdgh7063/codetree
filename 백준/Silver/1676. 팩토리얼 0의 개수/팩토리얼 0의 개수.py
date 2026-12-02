def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
N = int(input())
r = str(factorial(N))
c = 0
for i in range(len(r)-1, 0, -1):
    if r[i] == '0':
        c += 1
    else: break
print(c)