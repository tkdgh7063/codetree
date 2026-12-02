import sys
input = sys.stdin.readline
# print = sys.stdout.write

while True:
    n = float(input())
    if n == -1.0:
        break
    else:
        print("Objects weighing {:.2f} on Earth will weigh {:.2f} on the moon.".format(n, n * 0.167))