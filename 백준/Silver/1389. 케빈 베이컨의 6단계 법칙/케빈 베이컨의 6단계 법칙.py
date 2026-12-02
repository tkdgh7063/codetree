import sys

input = sys.stdin.readline


def solve():
    # 케빈 베이컨의 6가지 법칙
    # 모든 사람을 6단계 이내에서 서로 아는 사람으로 연결 가능
    # 아는 사람을 타고 들어가 몇 다리 내의 연결되는지
    # 케빈 베이컨 수 = 모든 사람과 케빈 베이컨 게임을 했을 때 나오는 단계의 합
    # 케빈 베이컨 수가 가장 적은 사람 구하기
    # 가장 적은 사람이 여러 명이면 번호가 가장 작은 사람 출력

    N, M = map(int, input().split())  # 유저 수, 친구 관계 수
    edges = [tuple(map(int, input().split())) for _ in range(M)]

    # 그래프의 플로이드-워셜 진행
    dist = [[float("inf")] * N for _ in range(N)]  # i에서 j로의 최소 거리
    for i in range(N):
        dist[i][i] = 0

    for u, v in edges:
        u -= 1
        v -= 1

        dist[u][v] = 1
        dist[v][u] = 1

    for k in range(N):
        for i in range(N):
            for j in range(N):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    min_kevin = float("inf")
    answer = -1
    for i in range(N):
        kevin = sum(dist[i])
        if kevin < min_kevin:
            min_kevin = kevin
            answer = i + 1

    print(answer)


if __name__ == "__main__":
    solve()
