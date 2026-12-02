import sys
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
s = input().split()
T, P = input().split()
T, P = int(T), int(P)

t = 0
for e in s:
    e = int(e)
    t += e // T
    if e%T != 0:
        t += 1
print(str(t) + "\n")
print(str(N//P) + " " + str(N%P))