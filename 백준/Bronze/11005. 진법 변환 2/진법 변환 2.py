res = ""
N, B = map(int, input().split())
a = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
while N:
    res += str(a[N % B])
    N = N // B
print(res[::-1])