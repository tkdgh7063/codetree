import sys
input = sys.stdin.readline
print = sys.stdout.write

# 둘째와 막내의 차이 = 첫째와 둘째의 차이
a = int(input())
b = int(input())
print(str(b+(b-a)))