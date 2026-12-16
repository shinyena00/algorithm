#실버1 - 미로 탐색 

import sys

input = lambda : sys.stdin.readline().rstrip()

n, m = map(int, input().split())
way = []
visit = [[False] * m for _ in range(n)]
stack = [(0,0)]
next_stack = []

for i in range(n):
    way.append(input())

pos = [(0, -1), (-1, 0), (1, 0), (0, 1)]
step = 0

while True:
    step += 1
    while stack:
        target = stack.pop()
        for i in pos:
            x = target[0] + i[0]
            if x < 0 or x >= n:
                continue
            y = target[1] + i[1]
            if y < 0 or y >= m:
                continue
            if x == n-1 and y == m-1:
                print(step+1)
                exit()
            if way[x][y] == '1' and visit[x][y] == False:
                next_stack.append((x,y))
                visit[x][y] = True
    stack = next_stack
    next_stack = []


#최단거리는 bfs로 구해야한다 -> 한 스텝에 갈 수 있는 곳을 모두 조사하는데 그게 퍼지는 느낌으로 생각을 하면 된다
#-> 토마토 문제를 풀었던 것과 같이 생각하면 된다
#최단 거리를 맞추는 문제라면 dfs가 맞다
#꼭 재귀를 쓰지 않아도 된다는 걸 알고가자