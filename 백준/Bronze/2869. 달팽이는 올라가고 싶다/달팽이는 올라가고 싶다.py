import sys
A, B, V = map(int, sys.stdin.readline().split())
print(int((V-A) / (A-B)) + ((V-A) % (A-B) > 0) + 1)