import sys

input = sys.stdin.readline
print = sys.stdout.write


def gcd(a, b):
    while a:
        a, b = b % a, a

    return b


def gcd_arr(nums):
    l = len(nums)
    answer = gcd(nums[0], nums[1])
    for i in range(2, l):
        answer = gcd(answer, nums[i])
    return answer


def lcm(a, b):
    return (a * b) // gcd(a, b)


N = int(input())
arr = [None] * N
for i in range(N):
    arr[i] = int(input())

temp = [None] * (N - 1)
for i in range(N - 1):
    temp[i] = arr[i + 1] - arr[i]

diff = arr[-1] - arr[0]
g = gcd_arr(temp)

print(str((diff // g) - N + 1) + "\n")
