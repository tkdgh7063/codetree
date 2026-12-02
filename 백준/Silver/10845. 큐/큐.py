import sys
from collections import deque

class Queue:
    def __init__(self):
        self.q = deque()
    
    def push(self, X):
        self.q.append(X)

    def pop(self):
        if len(self.q) > 0:
            return self.q.popleft()
        else: return -1

    def size(self):
        return len(self.q)

    def empty(self):
        return 1 if len(self.q) == 0 else 0

    def front(self):
        if self.empty():
            return -1
        else:
            return self.q[0]

    def back(self):
        if self.empty():
            return -1
        else:
            return self.q[-1]

N = int(sys.stdin.readline())
queue = Queue()
for _ in range(N):
    S = sys.stdin.readline().split()
    if S[0] == "push":
        # push
        queue.push(S[1])
    elif S[0] == "pop":
        # pop
        print(queue.pop())
    elif S[0] == "size":
        # size
        print(queue.size())
    elif S[0] == "empty":
        # empty
        print(queue.empty())
    elif S[0] == "front":
        # front
        print(queue.front())
    else:
        print(queue.back())