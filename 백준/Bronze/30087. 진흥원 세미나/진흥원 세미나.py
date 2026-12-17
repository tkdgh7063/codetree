import sys

input = sys.stdin.readline


def solve():
    seminars = {
        "Algorithm": "204",
        "DataAnalysis": "207",
        "ArtificialIntelligence": "302",
        "CyberSecurity": "B101",
        "Network": "303",
        "Startup": "501",
        "TestStrategy": "105",
    }

    for _ in range(int(input())):
        print(seminars[input().strip()])


if __name__ == "__main__":
    solve()
