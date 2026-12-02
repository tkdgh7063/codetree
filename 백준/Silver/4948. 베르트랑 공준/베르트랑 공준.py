import sys

input = sys.stdin.readline
print = sys.stdout.write

def sieve(limit):
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False  # 0과 1은 소수가 아님
    
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    
    return is_prime  # 소수 여부 리스트 반환

# 🔹 2n의 최댓값까지 미리 소수 여부를 구함 (n의 최대값을 고려해 넉넉하게 설정)
LIMIT = 123456 * 2  
prime_check = sieve(LIMIT)

while True:
    n = int(input().strip())
    if n == 0:
        break
    
    # 🔹 미리 구한 소수 리스트에서 개수 빠르게 세기 (O(1)처럼 동작)
    count = sum(prime_check[n+1: 2*n+1])
    print(str(count) + "\n")
