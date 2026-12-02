import sys
S = ['F', 'D', 'C', 'B', 'A']
C = sys.stdin.readline().strip()
c = S.index(C[0])
if C[-1] == '+':
    c += 0.3
elif C[-1] == '-':
    c -= 0.3
print(f'{c:.1f}')