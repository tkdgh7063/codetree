import sys
cord = sys.stdin.readlines()[1:]
cord.sort(key=lambda x : (int(x.split()[1]), int(x.split()[0])))
print("".join(cord))