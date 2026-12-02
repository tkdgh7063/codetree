import sys
N = int(sys.stdin.readline())
A = list(map(int, sys.stdin.readline().split()))
stack = []
answer = []
for a in A[::-1]:
    while stack and stack[-1] <= a:
        stack.pop()
    
    if stack:
        answer.append(str(stack[-1]))
    else:
        answer.append('-1')
    
    stack.append(a)
print(" ".join(answer[::-1]))