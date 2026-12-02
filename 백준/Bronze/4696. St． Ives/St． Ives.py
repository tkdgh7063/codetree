import sys
input = sys.stdin.readline
# print = sys.stdout.write

while True:
    n = input()[:-1]
    if n == '0':
        break
    else:
        n = float(n)
        res = 1 + n + n ** 2 + n ** 3 + n ** 4
        print("{:.2f}".format(res))