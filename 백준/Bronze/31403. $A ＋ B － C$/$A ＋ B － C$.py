import sys
input = sys.stdin.readline
print = sys.stdout.write

a = input().strip()
b = input().strip()
c = input().strip()

d = a+b
c = int(c)
print(str(int(a) + int(b) - c) + "\n")
print(str(int(d) - c))