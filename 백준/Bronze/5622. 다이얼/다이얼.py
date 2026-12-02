s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
time = 0
S = input()
arr = [3, 3, 3, 3, 3, 4, 3, 4]
for i in S:
    t = s.find(i)
    for j in range(len(arr)):
        t -= arr[j]
        if t < 0:
            time += j + 3
            break
print(time)