import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    N = int(input_data[0])
    A = list(map(int, input_data[1:N+1]))
    S = int(input_data[N+1])

    for i in range(N):
        if S <= 0:
            break

        end_index = min(N, i + S + 1)
        
        max_index = i
        max_value = A[i]

        for j in range(i + 1, end_index):
            if A[j] > max_value:
                max_index = j
                max_value = A[j]
        
        if max_index != i:
            A.pop(max_index)
            A.insert(i, max_value)
            S -= (max_index - i)

    print(*A)

if __name__ == "__main__":
    solve()