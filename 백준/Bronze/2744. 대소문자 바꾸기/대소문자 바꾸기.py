import sys
S = sys.stdin.readline()
for s in S:
    if ord('a') <= ord(s) <= ord('z'):
        print(s.upper(), end='')
    else:
        print(s.lower(), end='')