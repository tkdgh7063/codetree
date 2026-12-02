def calc(n):
    for i in range(n):
        if sum(map(int, str(i))) + i == n:
            return i
    return 0

print(calc(int(input())))