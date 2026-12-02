import sys
input = sys.stdin.readlines
print = sys.stdout.write

names = input()
for name in names:
    name = name.strip()
    for a in name:
        if a == "i":
            print("e")
        elif a == "e":
            print("i")
        elif a == "I":
            print("E")
        elif a == "E":
            print("I")
        else:
            print(a)
    print("\n")