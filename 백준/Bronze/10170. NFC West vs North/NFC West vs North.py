West = ['Seattle', 'San Francisco', 'Arizona', 'St. Louis']
W = [[13,3,0], [12, 4, 0], [10, 6, 0], [7, 9, 0]]
print('{0:15}{1:3}{2:>2}{3:>3}'.format("NFC West", "W", "L", "T"))
print('-' * 23)
for i in range(4):
    print('{0:15}{1:<3}{2:2}{3:>3}'.format(West[i], W[i][0], W[i][1], W[i][2]))

print()

North = ['Green Bay', 'Chicago', 'Detroit', 'Minnesota']
N = [[8,7,1], [8,8,0], [7,9,0], [5,10,1]]
print('{0:15}{1:3}{2:>2}{3:>3}'.format("NFC North", "W", "L", "T"))
print('-' * 23)
for i in range(4):
    print('{0:15}{1:<3}{2:2}{3:>3}'.format(North[i], N[i][0], N[i][1], N[i][2]))