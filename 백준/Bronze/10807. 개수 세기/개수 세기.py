N = int(input())
a = []
list(map(lambda x: a.append(int(x)), input().split()))
try:
    print(a.count(int(input())))
except ValueError:
    print("0")