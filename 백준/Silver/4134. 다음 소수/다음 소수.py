import sys
import math

input = sys.stdin.readline
print = sys.stdout.write

def check(num):
    if num == 0 or num == 1:
        return False
    
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

N = int(input())
for _ in range(N):
    num = int(input())
    while True:
        if check(num):
            break
        num += 1
    print(str(num) + "\n")