import sys
class Stack:
    def __init__(self):
        self.items = []
        self.top = 0
    
    def is_empty(self):
        return 1 if self.top == 0 else 0
    
    def push(self, X):
            self.items.append(X)
            self.top += 1

    def pop(self):
        if not self.is_empty():
            self.top -= 1
            return self.items.pop()
        else:
            return -1
    
    def peek(self):
        if not self.is_empty():
            return self.items[self.top - 1]
        else:
            return -1
    
    def size(self):
        return self.top

N = int(sys.stdin.readline())
stack = Stack()
for _ in range(N):
    cmd = sys.stdin.readline().split()
    if cmd[0] == "push":
        stack.push(cmd[1])
    elif cmd[0] == "pop":
        print(stack.pop())
    elif cmd[0] == "top":
        print(stack.peek())
    elif cmd[0] == "size":
        print(stack.size())
    elif cmd[0] == "empty":
        print(stack.is_empty())