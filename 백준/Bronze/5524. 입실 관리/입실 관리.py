import sys
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
for _ in range(N):
    word = input()[:-1].lower()
    print(word+"\n")