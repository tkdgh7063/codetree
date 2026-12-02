import sys
import heapq

input = sys.stdin.readline

def solve():
    N = int(input())
    lessons = [tuple(map(int, input().split())) for _ in range(N)]
    
    lessons.sort()
    
    rooms = []
    answer = 0
    
    for start, end in lessons:
        while rooms and rooms[0] <= start:
            heapq.heappop(rooms)
        
        heapq.heappush(rooms, end)
        
        answer = max(answer, len(rooms))
    
    print(answer)
    
    return

if __name__ == "__main__":
    solve()