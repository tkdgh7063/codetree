import sys
sys.setrecursionlimit(10 ** 6)

input = sys.stdin.readline

def solve():
    """
    정점 U를 루트로 하는 서브트리에 속한 정점 개수 출력
    정점 개수 N, 루트 번호 R, 쿼리 수 Q
    간선은 (u, v) 형태
    """
    
    N, R, Q = map(int, input().split())
    edges = [tuple(map(int, input().split())) for _ in range(N-1)] # u, v 형태
    U = [int(input()) for _ in range(Q)]
    
    # 트리 구성
    tree = {i: [] for i in range(1, N+1)}
    for u, v in edges:
        tree[u].append(v)
        tree[v].append(u)
    
    visited = [False] * (N+1)
    children = [0] * (N+1)
    def dfs(node):        
        child = 1
        visited[node] = True
        for next_node in tree[node]:
            if not visited[next_node]:
                child += dfs(next_node)
        
        children[node] = child
        return child

    dfs(R)
    for u in U:
        print(children[u])
    
    return

if __name__ == "__main__":
    solve()