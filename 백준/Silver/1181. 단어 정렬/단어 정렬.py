import sys
N = int(sys.stdin.readline())
words = list()
for _ in range(N):
    word = sys.stdin.readline().strip()
    words.append(word)
words = list(set(words))
words.sort()
words.sort(key=len)
print('\n'.join(words))