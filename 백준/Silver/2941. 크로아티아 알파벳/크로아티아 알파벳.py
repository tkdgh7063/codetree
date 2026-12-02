s = ['c=', 'c-', 'lj', 'nj', 's=', 'z=', 'd-']
S = input()
a, c = 0, 0
while (a < len(S)):
    if S[a] in ['c', 'l', 'n', 's', 'z', 'd']:
        if S[a:a+2] in s:
            a += 2
            c += 1
            continue
        elif S[a:a+3] == 'dz=':
            a += 3
            c += 1
            continue
    a += 1
    c += 1
print(c)