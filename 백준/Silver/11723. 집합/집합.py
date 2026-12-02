import sys

S = set()
M = int(sys.stdin.readline())
for _ in range(M):
    cmd = sys.stdin.readline().split()
    if cmd[0] == 'add':
        x = int(cmd[1])
        S.add(x)
    elif cmd[0] == 'remove':
        x = int(cmd[1])
        S.discard(x)
    elif cmd[0] == 'check':
        x = int(cmd[1])
        if x in S:
            sys.stdout.write("1\n")
        else:
            sys.stdout.write("0\n")
    elif cmd[0] == 'toggle':
        x = int(cmd[1])
        if x in S:
            S.remove(x)
        else:
            S.add(x)
    elif cmd[0] == 'all':
        S = set([i for i in range(1, 21)])
    else: # empty
        S = set()