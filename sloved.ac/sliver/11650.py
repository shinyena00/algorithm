#실버 5 - 좌표 정렬하기

import sys
input = sys.stdin.readline

n = int(input())
points = []

for i in range(n):
    x, y = map(int, input().split())
    points.append((x,y))

points.sort(key=lambda p: (p[0], p[1]))

for point in points:
    print(*point)