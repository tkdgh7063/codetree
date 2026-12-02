from collections import deque
import sys

input = sys.stdin.readline

def D(n):
    # D: n을 2배. 9999보다 크면 10000으로 나눈 나머지 (2n mod 10000)
    return (n * 2) % 10000
    
def S(n):
    # S: n-1을 저장. n이 0이면 9999 저장
    num = n - 1
    if num == -1:
        num = 9999
    
    return num

def L(n):
    # L: 각 자릿수를 왼쪽으로 회전시켜 저장
    num = (10 * n) % 10000
    num += n // 1000

    return num

def R(n):
    # R: 각 자릿수를 오른쪽으로 회전시켜 저장
    num = n // 10
    num += (n % 10) * 1000
    
    return num

OPERATIONS = [D, S, L, R]
COMMANDS = ["D", "S", "L", "R"]

def bfs(start, target):
    queue = deque()
    visited = [False] * 10000
    parent = [None] * 10000
    command = [None] * 10000
    
    queue.append(start)
    visited[start] = True
    
    while queue:
        curr = queue.popleft()
        
        if curr == target:
            path = []
            while parent[curr] is not None:
                path.append(command[curr])
                curr = parent[curr]
            return "".join(reversed(path))
        
        for idx, operation in enumerate(OPERATIONS):
            next_num = operation(curr)
            
            if not visited[next_num]:
                visited[next_num] = True
                parent[next_num] = curr
                command[next_num] = COMMANDS[idx]
                queue.append(next_num)

def solve():
    # A를 B로 바꾸는 최소한의 명령어 경로를 출력
    T = int(input()) # 테스트 케이스 개수
    queries = [tuple(map(int, input().split())) for _ in range(T)]
    
    for start, target in queries:
        commands = bfs(start, target)
        sys.stdout.write(commands + "\n")

if __name__ == "__main__":
    solve()