N = int(input())
a, sum = [], 0
list(map(lambda x: a.append(int(x)), input().split()))
M = max(a)
for i in a:
    sum += i/M*100
print(sum/N)