import sys

def selection_sort(arr, K):
    N = len(arr)
    count = 0
    for last in range(N-1, 0, -1):
        max_i = 0
        for i in range(last+1):
            if arr[i] > arr[max_i]:
                max_i = i
        if max_i != last:
            count += 1
            if count == K:
                print(arr[last], arr[max_i])
                return
            arr[last], arr[max_i] = arr[max_i], arr[last]
    if count < K:
        print(-1)
        return

N, K = map(int, sys.stdin.readline().split())
A = list(map(int, sys.stdin.readline().split()))
selection_sort(A, K)