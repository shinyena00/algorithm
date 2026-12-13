# 실버 1 - 절댓값 힙

import sys
import heapq

input = lambda: sys.stdin.readline().rstrip()

n = int(input())

h_pos = []
h_neg = []

for i in range(n):
    target = int(input())
    if target > 0:
        heapq.heappush(h_pos, target)
    elif target < 0:
        heapq.heappush(h_neg, -target)
    else:
        if h_pos and h_neg:
            if abs(h_pos[0]) < abs(h_neg[0]):
                print(heapq.heappop(h_pos))
            else:
                print(-heapq.heappop(h_neg))
        elif h_pos:
            print(heapq.heappop(h_pos))
        elif h_neg:
            print(-heapq.heappop(h_neg))
        else:
            print(0)


# heapq.heappush(h_neg, -target) 처럼 쓰면 이건 아예 양수로 만들어서 넣엇던 것이다