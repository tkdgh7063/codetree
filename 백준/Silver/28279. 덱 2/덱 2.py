import sys
from collections import deque

input = sys.stdin.readline
print = sys.stdout.write

queue = deque()
for _ in range(int(input())):
    command = list(map(int, input().split()))
    c = command[0]
    if c == 1:
        num = command[1]
        queue.appendleft(num)
    elif c == 2:
        num = command[1]
        queue.append(num)
    elif c == 3:
        if queue:
            print(str(queue.popleft()) + "\n")
        else: print("-1\n")
    elif c == 4:
        if queue:
            print(str(queue.pop()) + "\n")
        else: print("-1\n")
    elif c == 5:
        print(str(len(queue)) + "\n")
    elif c == 6:
        if queue:
            print('0\n')
        else: print('1\n')
    elif c == 7:
        if queue:
            print(str(queue[0]) + "\n")
        else: print('-1\n')
    elif c == 8:
        if queue:
            print(str(queue[-1]) + "\n")
        else: print('-1\n')