import sys
from collections import deque

input = sys.stdin.readline
#print = sys.stdout.write

queue = deque()
result = []

for _ in range(int(input())):
    command = input().split()
    
    if command[0] == 'push':
        queue.append(int(command[1]))
    elif command[0] == 'pop':
        result.append(str(queue.popleft() if queue else -1))
    elif command[0] == 'size':
        result.append(str(len(queue)))
    elif command[0] == 'empty':
        result.append(str(0 if queue else 1))
    elif command[0] == 'front':
        result.append(str(queue[0] if queue else -1))
    elif command[0] == 'back':
        result.append(str(queue[-1] if queue else -1))

# 한 번에 출력하여 성능 향상
sys.stdout.write("\n".join(result) + "\n")
