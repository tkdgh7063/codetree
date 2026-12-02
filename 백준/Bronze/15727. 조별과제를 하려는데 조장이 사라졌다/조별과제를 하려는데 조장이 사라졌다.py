import sys
from decimal import Decimal, getcontext
input = sys.stdin.readline
print = sys.stdout.write

L = int(input())
print(str(L // 5 + (L % 5 > 0)))