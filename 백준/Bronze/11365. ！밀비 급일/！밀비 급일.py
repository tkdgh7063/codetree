import sys
input = sys.stdin.readline
print = sys.stdout.write

while True:
    S = input()[:-1]
    if S == "END":
        break
    else:
        print(S[::-1]+"\n")