import sys
input = sys.stdin.readline
print = sys.stdout.write

flag = False
for i in range(5):
    S = input()[:-1]
    if "FBI" in S:
        print(str(i+1) + " ")
        flag = True
if not flag:
    print("HE GOT AWAY!")