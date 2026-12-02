import sys
from decimal import Decimal, getcontext
input = sys.stdin.readline
print = sys.stdout.write

getcontext().prec = 10**6
N = Decimal(input())
print(str(N % 20000303))