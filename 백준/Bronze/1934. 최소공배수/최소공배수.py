import sys

input = sys.stdin.readline
print = sys.stdout.write

def gcd(a, b):
    if a > b:
        a, b = b, a
    
    while a != 0:
        n = b % a
        b = a
        a = n
    
    return b

def lcm(a, b):
    g = gcd(a, b)
    a = a // g
    b = b // g
    return g * a * b

for _ in range(int(input())):
    A, B = map(int, input().split())
    print(str(lcm(A, B)) + "\n")