import sys
input = sys.stdin.readline
print = sys.stdout.write

while True:
    try:
        N, S = map(int, input().split())
        print(str(S // (N+1))+"\n")
    except:
        break