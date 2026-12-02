import sys
from collections import deque

N = int(sys.stdin.readline())
ans = []
stack = deque() # 스택 역할
arr = list(range(1, N+1)) # 1~N까지의 배열
num = deque() # 들어온 number 순서
for _ in range(N):
    num.append(int(sys.stdin.readline()))
able = True
for n in num:
    if n in stack: # 스택에 존재
        if stack[-1] == n:
            ans.append("pop")
            stack.pop()
        else:
            able = False
            break
    elif n in arr: # 스택에 없지만 arr에 존재
        idx = arr.index(n)
        stack.extend(arr[:idx])
        del arr[:idx+1]
        ans.extend(["push"]*(idx+1))
        ans.append("pop")
    else: # 존재하지 않음
        able = False
        break
if able:
    for c in ans:
        if c == 'push':
            sys.stdout.write("+\n")
        else:
            sys.stdout.write("-\n")
else:
    sys.stdout.write("NO")