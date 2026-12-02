import sys

input = sys.stdin.readline

def ccw(p1, p2, p3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    
    S = (x1*y2 + x2*y3 + x3*y1) - (x2*y1 + x3*y2 + x1*y3)
    
    if S > 0:
        return 1
    elif S == 0:
        return 0
    else:
        return -1

def is_intersect(l1, l2):
    p1, p2 = l1
    p3, p4 = l2
    
    ccw1 = ccw(p1, p2, p3) * ccw(p1, p2, p4)
    ccw2 = ccw(p3, p4, p1) * ccw(p3, p4, p2)
    
    if (ccw1 == 0 and ccw2 == 0):
        if p1 > p2:
            p1, p2 = p2, p1
        if p3 > p4:
            p3, p4 = p4, p3
        
        return p3 <= p2 and p1 <= p4
    
    return ccw1 <= 0 and ccw2 <= 0

def solve():
    # 두 선분의 교차 여부 (교차: 1, 아님: 0)
    # L1 = (x1, y1), (x2, y2)
    # L2 = (x3, y3), (x4, y4)
    
    x1, y1, x2, y2 = map(int, input().split())
    x3, y3, x4, y4 = map(int, input().split())
    
    p1 = (x1, y1)
    p2 = (x2, y2)
    p3 = (x3, y3)
    p4 = (x4, y4)
    
    l1 = (p1, p2)
    l2 = (p3, p4)
    
    isIntersect = is_intersect(l1, l2)
    
    answer = 1 if isIntersect else 0
    print(answer)
    
    return

if __name__ == "__main__":
    solve()