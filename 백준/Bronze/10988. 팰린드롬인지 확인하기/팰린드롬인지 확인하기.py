S = input()
if len(S) == 1: print(1)
else:
    for i in range((len(S) // 2) + 1):
        if S[i] == S[-i-1]:
            if i == (len(S) // 2) - 1:
                print(1, end="")
                break
        else:
            print(0, end="")
            break