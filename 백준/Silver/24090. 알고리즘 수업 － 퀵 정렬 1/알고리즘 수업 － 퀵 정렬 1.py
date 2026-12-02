import sys
sys.setrecursionlimit(10**4)

def quick_sort(A, p, r, K):
    if p < r:
        q = partition(A, p, r, K)
        quick_sort(A, p, q-1, K)
        quick_sort(A, q+1, r, K)

def partition(A, p, r, K):
    global count
    x = A[r]
    i = p-1
    
    for j in range(p, r):
        if A[j] <= x:
            i += 1
            A[i], A[j] = A[j], A[i]
            count += 1
            if count == K:
                print(min(A[i], A[j]), max(A[i], A[j]))
                exit()
    
    if (i+1 != r):
        A[i+1], A[r] = A[r], A[i+1]
        count += 1
        if count == K:
            print(min(A[i+1], A[r]), max(A[i+1], A[r]))
            exit()
    return i+1

N, K = map(int, sys.stdin.readline().split())
A = list(map(int, sys.stdin.readline().split()))
count = 0
quick_sort(A, 0, N-1, K)
print(-1)