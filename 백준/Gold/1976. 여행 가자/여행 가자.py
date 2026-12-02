import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

N = int(input())
M = int(input())

# 도시 그래프
city = []
for _ in range(N):
    con = list(map(int, input().split()))
    city.append(con)

route = list(map(int, input().split()))

def find(x):
    if parent[x] == x:
        return x
    
    parent[x] = find(parent[x])
    return parent[x]

def union(a, b):
    root_a = find(a)
    root_b = find(b)
    
    if root_a != root_b:
        if node_rank[root_a] < node_rank[root_b]:
            parent[root_a] = root_b
        elif node_rank[root_a] == node_rank[root_b]:
            parent[root_a] = root_b
            node_rank[root_a] += 1
        else:
            parent[root_b] = root_a


# 도시 이름은 1~N
# 인덱스는 0~(N-1)
parent = [i for i in range(N)]
node_rank = [0] * N

# 그룹 나누기
for i in range(N):
    for j in range(N):
        if city[i][j] == 1:
            union(i, j)

p = find(route[0] - 1)
for city in route:
    if find(city - 1) != p:
        print("NO")
        exit(0)
print("YES")