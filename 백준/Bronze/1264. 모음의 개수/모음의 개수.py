import sys
input = sys.stdin.readline
print = sys.stdout.write

while True:
    S = input()[:-1]
    if S == "#":
        break
    else:
        cnt = 0
        for a in S:
            if a in ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']:
                cnt += 1
        print(str(cnt)+"\n")