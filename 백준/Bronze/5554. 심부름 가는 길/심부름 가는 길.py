import sys
input = sys.stdin.readline
print = sys.stdout.write

m = 0
for _ in range(4):
    m += int(input())
print(str(m // 60)+"\n"+str(m % 60))