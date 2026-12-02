import sys
sys.setrecursionlimit(10**6)

input = sys.stdin.read

pre_order = list(map(int, input().split()))

def post_order(start, end):
    if start > end:
        return
    
    root = pre_order[start]
    idx = start + 1
    
    while idx <= end:
        if pre_order[idx] > root:
            break
        idx += 1
    
    post_order(start + 1, idx - 1)
    post_order(idx, end)
    print(root)

post_order(0, len(pre_order) - 1)