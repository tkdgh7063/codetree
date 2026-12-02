import sys
text = sys.stdin.readline().strip()
bomb = sys.stdin.readline().strip()

bomb_list = list(bomb)
bomb_len = len(bomb)
stack = []
for s in text:
    stack.append(s)
    
    if (stack[-bomb_len:] == bomb_list):
        for _ in range(bomb_len):
            stack.pop()

if stack:
    print("".join(stack))
else:
    print("FRULA")