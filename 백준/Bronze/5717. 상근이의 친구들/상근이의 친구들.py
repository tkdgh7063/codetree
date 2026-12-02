import sys
input = sys.stdin.readline
print = sys.stdout.write

while True:
    M, F = map(int, input().split())
    if M == 0 and F == 0:
        break
    else:
        print(str(M+F)+"\n")