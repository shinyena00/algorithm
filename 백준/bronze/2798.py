#브론즈 2 - 블랙잭 

import sys
input = sys.stdin.readline

n, m = map(int, input().split())
cardlist = []

cardlist = list(map(int, input().split()))
cardlist = [c for c in cardlist if c <= m - 2]
cardlist.sort(reverse=True)

length = len(cardlist)
best = 0

for j in range(length-2):
    for k in range(j+1, length-1):
        for o in range(k+1, length):
            temp = cardlist[j] + cardlist[k] + cardlist[o]
            best = best if (best > temp or temp > m) else temp

print(best)