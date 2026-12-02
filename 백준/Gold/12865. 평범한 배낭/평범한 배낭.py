import sys

input = sys.stdin.readline

def solve():
    N, K = map(int, input().split())
    items = [tuple(map(int, input().split())) for _ in range(N)] # 무게, 가치
    
    # dp[i] = i 무게만큼 담았을 때 최대 가치
    dp = [-float('inf')] * (K+1)
    dp[0] = 0
    
    for w, v in items:
        for j in range(K, -1, -1):
            if j >= w:
                if dp[j-w] == -float('inf'):
                    continue
                
                dp[j] = max(dp[j], dp[j-w] + v)
    
    print(max(dp))
    
    return

if __name__ == "__main__":
    solve()