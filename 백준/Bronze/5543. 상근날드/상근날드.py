import sys
input = sys.stdin.readline
print = sys.stdout.write

burger = [None] * 3
drink = [None] * 2
for i in range(3):
    burger[i] = int(input())
for i in range(2):
    drink[i] = int(input())
print(str(min(burger) + min(drink) - 50))