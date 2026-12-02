import sys

input = sys.stdin.readline
print = sys.stdout.write

formula = input().rstrip()
a = formula.split('-')

for i in range(len(a)):
    a[i] = a[i].split('+')

for i in range(len(a)):
    for j in range(len(a[i])):
        s = a[i][j]
        if s.startswith('0'):
            idx = 0
            while s[idx] == '0':
                idx += 1
            a[i][j] = a[i][j][idx:]

for i in range(len(a)):
    res = 0
    for j in range(len(a[i])):
        res += int(a[i][j])
    a[i] = res

ans = a[0]
for i in range(1, len(a)):
    ans -= a[i]

print(str(ans) + "\n")