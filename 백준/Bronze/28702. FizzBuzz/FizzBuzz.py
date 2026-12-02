import sys
input = sys.stdin.readline
print = sys.stdout.write

for i in range(3):
    try:
        n = int(input())
    except:
        pass
    else:
        n = n+(3-i)
if n % 3 == 0:
    if n % 5 == 0:
        print("FizzBuzz")
    else:
        print("Fizz")
else:
    if n % 5 == 0:
        print("Buzz")
    else:
        print(str(n))