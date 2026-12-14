
#골드 5 - 적록색약

import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
color  = []
person1 = 0 #색인 x
person2 = 0 #색인 o
start = (0,0)
stack = [start]
seek = [[False] * n for _ in range(n)] 

for i in range(n):
    line = list(input())
    color.append(line)

pos = [(1, 0), (-1, 0), (0, 1), (0, -1)]

seek[start[0]][start[1]] = True

day = 0

while stack:
    person1 += 1
    target_color = color[start[0]][start[1]]

    while stack:
        target = stack.pop()
        for step in pos:
            temp = (step[0] + target[0], step[1] + target[1])
            if ((temp[0] < n and temp[0] >= 0) and
                (temp[1] < n and temp[1] >= 0)):
                if seek[temp[0]][temp[1]] == False:
                    if color[temp[0]][temp[1]] == target_color:
                        seek[temp[0]][temp[1]] = True
                        stack.append(temp)
    found = False
    for i in range(0, n):
        for j in range(0, n):
            if seek[i][j] == False:
                start = (i, j)
                stack = [start]
                seek[start[0]][start[1]] = True
                found = True
                break
        if found:
            break


start = (0,0)
stack = [start]
seek = [[False] * n for _ in range(n)]
seek[start[0]][start[1]] = True

while stack:

    person2 += 1

    target_color = color[start[0]][start[1]]

    if target_color == "G":
        green = True
        red = False
    elif target_color == "R":
        red = True
        green = False
    else:
        green = False
        red = False

    while stack:
        target = stack.pop()
        for step in pos:
            temp = (step[0] + target[0], step[1] + target[1])
            if ((temp[0] < n and temp[0] >= 0) and
                (temp[1] < n and temp[1] >= 0)):
                if seek[temp[0]][temp[1]] is False:
                    if green or red:
                        if color[temp[0]][temp[1]] == "R" or color[temp[0]][temp[1]] == "G":
                            stack.append(temp)
                            seek[temp[0]][temp[1]] = True
                    elif color[temp[0]][temp[1]] == target_color:
                        seek[temp[0]][temp[1]] = True
                        stack.append(temp)
    found = False
    for i in range(0, n):
        for j in range(0, n):
            if seek[i][j] is False:
                start = (i, j)
                stack = [start]
                seek[start[0]][start[1]] = True
                found = True
                break
        if found:
            break


print(f"{person1} {person2}")

