import sys
N = int(sys.stdin.readline())
towers = list(map(int, sys.stdin.readline().split()))
stack = []
answer = []
for index, height in enumerate(towers):
    while stack and stack[-1][1] < height:
        stack.pop()
    
    if not stack:
        answer.append('0')
    else:
        answer.append(str(stack[-1][0]))
    
    stack.append([index+1, height])
print(" ".join(answer))