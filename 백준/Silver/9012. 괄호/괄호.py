import sys

T = int(sys.stdin.readline())
for _ in range(T):
    stack = []
    PS = sys.stdin.readline().strip()
    is_valid = True
    
    for p in PS:
        if p == "(":
            stack.append(p)
        else:
            if not stack:
                is_valid = False
                break
            else:
                stack.pop()

    if is_valid and not stack:
        print("YES")
    else:
        print("NO")