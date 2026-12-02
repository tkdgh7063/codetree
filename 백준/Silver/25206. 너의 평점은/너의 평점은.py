s = ['F', 'D', 'C', 'B', 'A']
r, c = 0, 0
for _ in range(20):
    I = input().split()
    a = 0
    if I[-1][0] in s:
        b = float(I[1])
        a += s.index(I[2][0])
        if I[2][-1] == "+":
            a += 0.5
        r += a * b
        c += b
print("{:.6f}".format(round(r / c, 6)))