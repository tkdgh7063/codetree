NAME = ['N2 Bomber', 'J-Type 327', 'NX Cruiser', 'N1 Starfighter', 'Royal Cruiser']
C = ['Heavy Fighter', 'Light Combat', 'Medium Fighter', 'Medium Fighter', 'Light Combat']
D = ['L', 'U', 'L', 'U', 'L']
N = [21, 1, 18, 25, 4]
print('{0:15}{1:15}{2:11}{3:10}'.format("SHIP NAME", "CLASS", 'DEPLOYMENT', 'IN SERVICE'))
for i in range(5):
    print('{0:15}{1:15}{2:11}{3:10}'.format(NAME[i], C[i], "Limited" if D[i] == "L" else "Unlimited", str(N[i])))