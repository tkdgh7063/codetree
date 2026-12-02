import sys

input = sys.stdin.readline
print = sys.stdout.write

class Stack:
    def __init__(self):
        self.arr = []

    def size(self):
        return len(self.arr)

    def isEmpty(self):
        return not self.arr  # 리스트가 비어있으면 False, 비어있지 않으면 True

    def push(self, num):
        self.arr.append(num)

    def pop(self):
        return self.arr.pop() if self.arr else -1  # 리스트가 비어있지 않으면 pop 수행

    def peek(self):
        return self.arr[-1] if self.arr else -1  # 리스트가 비어있지 않으면 맨 위 요소 반환

s = Stack()
N = int(input())
result = []

for _ in range(N):
    command = input().split()
    if command[0] == "1":  # push
        s.push(int(command[1]))
    elif command[0] == "2":  # pop
        result.append(str(s.pop()))
    elif command[0] == "3":  # size
        result.append(str(s.size()))
    elif command[0] == "4":  # isEmpty
        result.append(str(1 if s.isEmpty() else 0))
    elif command[0] == "5":  # peek (top)
        result.append(str(s.peek()))

# 한 번에 출력하여 성능 향상
print("\n".join(result) + "\n")
