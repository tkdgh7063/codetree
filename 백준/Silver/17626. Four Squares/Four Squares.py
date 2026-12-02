# 메모
import sys
def solution(N):
    if (N**.5).is_integer(): return 1

    set_1 = {i**2 for i in range(int(N**.5),0,-1)} # N 이하 제곱수들
    for i in set_1:
        if N-i in set_1: return 2
    
    while N%4==0:
        N //= 4    
    return 4 if N%8==7 else 3

sys.stdout.write(str(solution(int(sys.stdin.readline()))))