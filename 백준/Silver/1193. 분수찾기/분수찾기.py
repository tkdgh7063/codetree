X = int(input())
s, n = 1, 1
while X - s >= n:
    s += n
    n += 1
if n % 2:
    print(f"{n-X+s}/{1+X-s}")
else:
    print(f"{1+X-s}/{n-X+s}")