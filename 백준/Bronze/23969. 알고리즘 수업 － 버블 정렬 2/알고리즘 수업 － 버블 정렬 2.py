import sys

def bubble_sort(arr, k):
    N = len(arr)
    count = 0
    for last in range(N, 1, -1):
        for i in range(last-1):
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                count += 1
                if count == k:
                    print(*arr)
                    return
    if count < K:
        print(-1)
        return

N, K = map(int, sys.stdin.readline().split())
A = list(map(int, sys.stdin.readline().split()))
bubble_sort(A, K)