import sys
from collections import deque

class Deque:
    def __init__(self):
        self.q = deque()
    
    def push_front(self, X):
        self.q.appendleft(X)
    
    def push_back(self, X):
        self.q.append(X)
    
    def pop_front(self):
        if len(self.q) > 0:
            return self.q.popleft()
        else: return -1
    
    def pop_back(self):
        if len(self.q) > 0:
            return self.q.pop()
        else: return -1
    
    def size(self):
        return len(self.q)
    
    def empty(self):
        return 1 if len(self.q) == 0 else 0
        
    def front(self):
        return self.q[0] if len(self.q) > 0 else -1
    
    def back(self):
        return self.q[-1] if len(self.q) > 0 else -1

N = int(sys.stdin.readline())
deque = Deque()
for _ in range(N):
    S = sys.stdin.readline().split()
    if S[0] == "push_front":
        # push
        deque.push_front(S[1])
    elif S[0] == "push_back":
        deque.push_back(S[1])
    elif S[0] == "pop_front":
        # pop
        print(deque.pop_front())
    elif S[0] == "pop_back":
        print(deque.pop_back())
    elif S[0] == "size":
        # size
        print(deque.size())
    elif S[0] == "empty":
        # empty
        print(deque.empty())
    elif S[0] == "front":
        # front
        print(deque.front())
    else:
        print(deque.back())