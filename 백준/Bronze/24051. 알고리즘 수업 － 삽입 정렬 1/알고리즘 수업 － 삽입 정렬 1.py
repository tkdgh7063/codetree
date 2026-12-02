import sys

def insertion_sort(arr, K):
    N = len(arr)
    count = 0
    for i in range(1, N):
        key = arr[i]
        j = i-1
        
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            count += 1
            if count == K:
                print(arr[j+1])
                return
            j -= 1
        
        if (i != (j+1)):
            arr[j+1] = key
            count += 1
            if count == K:
                print(key)
                return
    
    if count < K:
        print(-1)
        return

N, K = map(int, sys.stdin.readline().split())
arr = list(map(int, sys.stdin.readline().split()))
insertion_sort(arr, K)