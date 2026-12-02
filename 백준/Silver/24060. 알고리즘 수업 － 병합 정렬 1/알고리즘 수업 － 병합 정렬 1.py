import sys

def merge_sort(A, p, r, K):
    if p < r:
        q = (p+r) // 2
        merge_sort(A, p, q, K)
        merge_sort(A, q+1, r, K)
        merge(A, p, q, r, K)

def merge(A, p, q, r, K):
    global count
    i, j = p, q+1
    t = 1
    
    while i <= q and j <= r:
        if A[i] <= A[j]:
            tmp[t] = A[i]
            t += 1
            i += 1
        else:
            tmp[t] = A[j]
            t += 1
            j += 1
    
    while i <= q:
        tmp[t] = A[i]
        t += 1
        i += 1
    
    while j <= r:
        tmp[t] = A[j]
        t += 1
        j += 1
    
    i = p
    t = 1
    while i <= r:
        A[i] = tmp[t]
        count += 1
        if count == K:
            print(A[i])
            exit()
        i += 1
        t += 1

N, K = map(int, sys.stdin.readline().split())
A = list(map(int, sys.stdin.readline().split()))
tmp = [None] * (N+1)
count = 0
merge_sort(A, 0, N-1, K)
print(-1)