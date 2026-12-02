c = 0
for _ in range(int(input())):
    S = input()
    c += list(S) == sorted(S, key=S.find)
print(c)