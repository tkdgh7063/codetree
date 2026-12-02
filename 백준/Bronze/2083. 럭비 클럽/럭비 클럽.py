import sys
input = sys.stdin.readline
print = sys.stdout.write

while True:
    i = input().split()
    if i == ['#', '0', '0']:
        break
    else:
        if int(i[1]) > 17 or int(i[2]) >= 80:
            print(i[0] + " Senior\n")
        else:
            print(i[0] + " Junior\n")