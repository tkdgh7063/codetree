import sys

input = sys.stdin.readline

def solve():
    N, S = map(int, input().split())
    seq = list(map(int, input().split()))
    
    left, right = 0, 0
    res = 0
    answer = float('inf')
    
    # 수열 끝까지 순회
    while right < N:
        # 오른쪽의 원소 추가
        res += seq[right]
        right += 1
        
        while res >= S:
            answer = min(answer, right-left)
            res -= seq[left]
            left += 1
    
    if answer == float('inf'):
        print(0)
    else:
        print(answer)
    
    return

if __name__ == "__main__":
    solve()