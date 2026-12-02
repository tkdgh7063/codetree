import sys
cord = sys.stdin.readlines()[1:]
cord.sort(key=lambda x : (int(x.split()[0]), int(x.split()[1])))
print("".join(cord))