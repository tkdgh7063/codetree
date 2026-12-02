import sys

while True:
    a = int(input())
    if a < 0:
        break
    f = [1]
    c = 2
    for i in range(2, int(a ** 0.5) + 1):
        if a % i == 0:
            f.append(i)
            f.append(a // i)
    if sum(f) == a:
        print(a, "= ", end="")
        print(*sorted(list(f)), sep=" + ")
    else:
        print(f'{a} is NOT perfect.')