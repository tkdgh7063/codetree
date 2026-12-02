import sys

N, d, k, c = map(int, sys.stdin.readline().split())
sushi = [int(sys.stdin.readline().strip()) for _ in range(N)]

total_types = 0
count = [0] * (d+1)
left, right = 0, k

for i in range(k):
    if count[sushi[i]] == 0:
        total_types += 1
    count[sushi[i]] += 1
max_sushi = total_types + (1 if count[c] == 0 else 0)

for i in range(N):
    out_sushi = sushi[i]
    count[out_sushi] -= 1
    if count[out_sushi] == 0:
        total_types -= 1
    
    in_sushi = sushi[(i+k)%N]
    count[in_sushi] += 1
    if count[in_sushi] == 1:
        total_types += 1
    
    current_types = total_types + (1 if count[c] == 0 else 0)
    max_sushi = max(max_sushi, current_types)

print(max_sushi)