#실버 2 - 최대 힙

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
            print(-heapq.heappop(h))
    else:
        heapq.heappush(h, -num)

# 최대힙은 부호를 바꿔서 넣고 부호를 바꿔서 내면 된다