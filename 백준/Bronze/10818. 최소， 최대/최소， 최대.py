N = int(input())
a = []
list(map(lambda x: a.append(int(x)), input().split()))
print(min(a), max(a))