import sys

input = sys.stdin.readline
print = sys.stdout.write

a,b,c,d,e,f = map(int, input().split())
found = False
for x in range(-999, 1000):
    for y in range(-999, 1000):
        if a*x + b*y == c and d*x + e*y == f:
            found = True
            print(str(x) + " " + str(y))
            break
    if found: break