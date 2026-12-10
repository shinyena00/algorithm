#실버 2 - 최소 힙

import sys
import heapq

input = lambda: sys.stdin.readline().rstrip()

n = int(input())

h = []

for i in range(n):
    num = int(input())
    if num == 0:
        if not h:
            print(0)
        else:
            print(heapq.heappop(h))
    else:
        heapq.heappush(h, num)