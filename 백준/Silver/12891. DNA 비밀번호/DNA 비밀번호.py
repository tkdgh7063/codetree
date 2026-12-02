import sys

DNA_BASES = ["A", "C", "G", "T"]

def check_cond(cond, req_cond):
    n = 0
    for base in DNA_BASES:
        if cond[base] < req_cond[base]:
            return 0
    return 1

S, P = map(int, sys.stdin.readline().split())
DNA = sys.stdin.readline().strip()
cond = list(map(int, sys.stdin.readline().split()))

req_cond = {}
for i, base in enumerate(DNA_BASES):
    req_cond[base] = cond[i]

answer = 0
left, right = 0, P

window = DNA[:right]
p_cond = {'A': 0, 'C': 0, 'G':0, 'T': 0}
for dna in window:
    p_cond[dna] += 1
if check_cond(p_cond, req_cond):
        answer += 1

for _ in range(S-P):
    p_cond[DNA[left]] -= 1
    p_cond[DNA[right]] += 1
    if check_cond(p_cond, req_cond):
        answer += 1
    left, right = left+1, right+1
print(answer)