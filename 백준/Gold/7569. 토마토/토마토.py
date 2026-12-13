
#골드 5 - AC

import sys
input = lambda: sys.stdin.readline().rstrip()

m, n, h = map(int, input().split())
tomato  = [[] for _ in range(h)]
stack = []
blank = 0

for i in range(h):
    for j in range(n):
        line = list(map(int, input().split()))
        tomato[i].append(line)
        for k in range(m):
            if line[k] == 1:
                stack.append((i, j, k))
            elif line[k] == -1:
                blank += 1

pos = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]

tommorow = set()
total = n * m * h - blank
day = 0

while stack:
    day += 1
    while stack:
        target = stack.pop()
        for step in pos:
            temp = (step[0] + target[0], step[1] + target[1], step[2] + target[2])
            if ((temp[0] < h and temp[0] >= 0) and
                (temp[1] < n and temp[1] >= 0) and
                (temp[2] < m and temp[2] >= 0)):
                if tomato[temp[0]][temp[1]][temp[2]] == 0:
                    tommorow.add(temp)
                    tomato[temp[0]][temp[1]][temp[2]] = 1
    stack = list(tommorow)
    tommorow = set()

for layer in tomato:
    for row in layer:
        if 0 in row:
            print(-1)
            exit()
else:
    print(day-1)

#tomato  = [[] for _ in range(h)] -> []안의 for문을 넣는 문법을 사용해 다차원 구현
#방식을 바꾸면 그 밑의 연산들을 다 체크해줘야하는 것 잊지 말기

#입력받았던 리스트를 이용해서 바꿔서 쓸 수 있다는 생각하기

#for문 돌리고 for문 하나가 끝났을 때의 의미를 잘 생각해보기

