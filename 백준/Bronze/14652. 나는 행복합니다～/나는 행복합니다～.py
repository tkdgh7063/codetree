import sys
input = sys.stdin.readline
print = sys.stdout.write

N, M, K = map(int, input().split())
print(str(K // M) + " " + str(K % M))