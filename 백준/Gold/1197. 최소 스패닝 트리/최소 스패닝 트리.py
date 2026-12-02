import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.readline

V, E = map(int, input().split())
edges = []
for _ in range(E):
    A, B, C = map(int, input().split())
    edges.append((C, A, B))

# 가중치 정렬
edges.sort()

# 유니온-파인드
def find(x):
    if parent[x] == x:
        return x
    
    parent[x] = find(parent[x])
    return parent[x]

def union(a, b):
    root_a = find(a)
    root_b = find(b)
    
    if root_a != root_b:
        parent[root_b] = root_a

parent = [i for i in range(V+1)]

w_sum = 0
e = 0
for w, cur, nxt in edges:
    if find(cur) != find(nxt):
        union(cur, nxt)
        e += 1
        w_sum += w
        if e == V-1:
            break

print(w_sum)