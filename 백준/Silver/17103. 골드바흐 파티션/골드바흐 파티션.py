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

def count(num):
    answer = 0
    # 6 => 15 24 33
    for i in range(2, (num // 2) + 1):
        if prime_check[i] and prime_check[num - i]:
            answer += 1
    
    return answer

# 🔹 2n의 최댓값까지 미리 소수 여부를 구함 (n의 최대값을 고려해 넉넉하게 설정)
LIMIT = 1_000_000
prime_check = sieve(LIMIT)

T = int(input())
for _ in range(T):
    N = int(input())
    print(str(count(N)) + "\n")