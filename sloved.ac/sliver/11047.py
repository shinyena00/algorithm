#실버4 - 동전0

import sys
input = lambda: sys.stdin.readline().rstrip()

n, k = map(int, input().split())

coins = []

for i in range(n):
    coins.append(int(input()))

coins.sort(reverse=True)
count = 0

for coin in coins:
    step = k // coin
    count += step
    k -= coin * step
    if k == 0:
        break

print(count)