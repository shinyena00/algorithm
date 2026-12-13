
#골드 5 - 토마토

import sys
input = lambda: sys.stdin.readline().rstrip()

m, n = map(int, input().split())
tomato  = []
stack = []
blank = 0

for i in range(n):
    line = list(map(int, input().split()))
    tomato.append(line)
    for k in range(m):
        if line[k] == 1:
            stack.append((i, k))

pos = [(1, 0), (-1, 0), (0, 1), (0, -1)]

tommorow = set()
day = 0

while stack:
    day += 1
    while stack:
        target = stack.pop()
        for step in pos:
            temp = (step[0] + target[0], step[1] + target[1])
            if ((temp[0] < n and temp[0] >= 0) and
                (temp[1] < m and temp[1] >= 0)):
                if tomato[temp[0]][temp[1]] == 0:
                    tommorow.add(temp)
                    tomato[temp[0]][temp[1]] = 1
    stack = list(tommorow)
    tommorow = set()

for row in tomato:
    if 0 in row:
        print(-1)
        exit()
else:
    print(day-1)


