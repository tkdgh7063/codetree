import sys
input = sys.stdin.readline
print = sys.stdout.write

skill = list(map(int, input().split()))
print(str(abs(sum(skill) - 2 * (max(skill) + min(skill)))))