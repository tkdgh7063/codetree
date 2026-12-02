import sys
input = sys.stdin.readline
print = sys.stdout.write

angle = [None] * 3
for i in range(3):
    angle[i] = int(input())

if angle[0] == angle[1] == angle[2] == 60:
    print("Equilateral")
else:
    if sum(angle) != 180:
        print("Error")
    else:
        if angle[0] == angle[1] or angle[1] == angle[2] or angle[2] == angle[0]:
            print("Isosceles")
        else:
            print("Scalene")