alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
s = input().upper()
num = list()
for a in alpha:
    num.append((s.count(a), a))
num.sort()
print(num[-1][1] if num[-1][0] != num[-2][0] else "?")