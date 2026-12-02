import sys
from collections import deque

def is_b(S):
    a = deque()
    for j in S:
        if j == '(' or j == '[':
            a.append(j)
            continue
        elif j == ')':
            if len(a) == 0: # no
                return False
            if a.pop() != '(':
                return False
        elif j == ']':
            if len(a) == 0: # no
                return False
            if a.pop() != '[':
                return False
    if len(a) == 0:
        return True
    else:
        return False

while True:
    S = sys.stdin.readline()[:-1]
    if S == ".":
        break
    if is_b(S[:-1]):
        sys.stdout.write("yes\n")
    else:
        sys.stdout.write("no\n")