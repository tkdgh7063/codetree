N, X = map(int, input().split())
a = []
list(map(lambda x: a.append(int(x)), input().split()))
for i in a:
    if i < X:
        print(i, end=" ")