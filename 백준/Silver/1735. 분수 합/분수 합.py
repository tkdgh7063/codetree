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


a1, a2 = map(int, input().split())
b1, b2 = map(int, input().split())
# 분자 = a1 * b2 + a2 * b1
numerator = a1 * b2 + a2 * b1
# 분모 = a2*b2
denominator = a2 * b2
# 분자 / 분모 약분
g = gcd(numerator, denominator)
print(str(numerator // g) + " " + str(denominator // g) + "\n")