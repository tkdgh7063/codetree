import sys

input = sys.stdin.readline
print = sys.stdout.write

def z_search(N, r, c, x, y, count):
    if N == 0:
        return count

    mid = 2 ** (N - 1)

    if r < x + mid:
        if c < y + mid: # 1사분면
            return z_search(N - 1, r, c, x, y, count)
        else: # 2사분면
            return z_search(N - 1, r, c, x, y + mid, count + mid * mid)
    else:
        if c < y + mid: # 3사분면
            return z_search(N - 1, r, c, x + mid, y, count + mid * mid * 2)
        else: # 4사분면
            return z_search(N - 1, r, c, x + mid, y + mid, count + mid * mid * 3)


N, r, c = map(int, input().split())
count = z_search(N, r, c, 0, 0, 0)
print(str(count) + "\n")
