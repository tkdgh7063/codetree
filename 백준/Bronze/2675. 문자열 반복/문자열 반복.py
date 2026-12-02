for _ in range(int(input())):
    R, S = input().split()
    P = ""
    for i in S:
        for _ in range(int(R)):
            P += i
    print(P)