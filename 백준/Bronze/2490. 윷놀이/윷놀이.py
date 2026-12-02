import sys
input = sys.stdin.readline
print = sys.stdout.write

a = ['D', 'C', 'B', 'A', 'E']
for _ in range(3):
    i = input().split()
    c = i.count('1')
    print(a[c]+"\n")