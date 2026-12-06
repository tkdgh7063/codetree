import sys

input = sys.stdin.readline


def solve():
    # () = 2
    # [] = 3
    # (X) = 2 * X
    # [X] = 3 * X
    # XY = X + Y

    string = list(input().strip())

    stack = []
    answer = 0
    for i in range(len(string)):
        s = string[i]

        if s == "(" or s == "[":
            stack.append([s, 0])
        else:
            if not stack:
                print(0)
                return

            if s == ")":
                p, num = stack.pop()
                if p == "(":
                    if num == 0:
                        num = 2
                    else:
                        num *= 2

                    if stack:
                        stack[-1][1] += num
                    else:
                        answer += num
                else:
                    print(0)
                    return

            elif s == "]":
                p, num = stack.pop()
                if p == "[":
                    if num == 0:
                        num = 3
                    else:
                        num *= 3

                    if stack:
                        stack[-1][1] += num
                    else:
                        answer += num
                else:
                    print(0)
                    return

    if stack:
        print(0)
    else:
        print(answer)


if __name__ == "__main__":
    solve()
