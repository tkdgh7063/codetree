import sys
from collections import deque

for _ in range(int(sys.stdin.readline())):
    p = sys.stdin.readline()[:-1]
    sys.stdin.readline()
    x = deque((eval(sys.stdin.readline())))
    rev = False
    err = False
    for c in p:
        if c == "R":
            rev = not rev
        else:
            if len(x) == 0:
                sys.stdout.write("error\n")
                err = True
                break
            if rev:
                x.pop()
            else:
                x.popleft()
            
    if len(x):
        sys.stdout.write("[")
        if rev:
            x = reversed(list(x))
            print(*x, sep=",", end='')
        else:
            x = list(x)
            print(*x, sep=",", end='')
        sys.stdout.write("]\n")
    elif err == False:
        sys.stdout.write("[]\n")