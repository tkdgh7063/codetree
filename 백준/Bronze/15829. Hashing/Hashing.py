import sys
L = int(sys.stdin.readline())
S = sys.stdin.readline()
num = 0
for a in range(L):
    num += (ord(S[a]) - ord('a') + 1) * (31 ** a)
print(num % 1234567891)