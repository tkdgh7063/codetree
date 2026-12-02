import sys
from collections import deque

input = sys.stdin.readline
#print = sys.stdout.write

# 학생의 대기순번 리스트 => waiting_num

# 대기 순번 체크 => waiting_num.popleft() or stack[-1]
# waiting_num.popleft()가 맞다면 그냥 +1
# stack[-1]가 맞다면 stack.append()
# 둘 다 아니라면 => stack.append(대기순번)


stack = deque()

N = int(input())
waiting_num = deque(list(map(int, input().split())))

current_num = 1
while waiting_num:
    num = waiting_num[0]
    if num == current_num:
        # 해당 순번이 맞을 경우
        waiting_num.popleft()
        current_num += 1
    elif stack and stack[-1] == current_num:
        stack.pop()
        current_num += 1
    else:
        # 해당 순번이 아닐 경우
        waiting_num.popleft()
        stack.append(num)

while stack:
    if current_num == stack.pop():
        current_num += 1
    else:
        break

print(str("Nice") if N == current_num - 1 else str("Sad"))