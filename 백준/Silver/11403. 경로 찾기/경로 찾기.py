#실버1 - 경로 찾기

import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())

way = []
result = [[0] * n for _ in range(n)]
vertex = dict()

for i in range(n):
    vertex[i] = []
    line = list(map(int, input().split()))
    for j in range(n):
        if line[j] == 1:
            vertex[i].append(j)

for i in range(n):
    stack = []
    stack.extend(vertex[i])
    while stack:
        step = stack.pop()
        if result[i][step] == 1:
            continue
        result[i][step] = 1
        stack.extend(vertex[step])

for i in range(n):
    print(*result[i])

#백트래킹은 그 경로가 필요할 때만 하면된다
#단순히 갈 수 있나만 할 때는 단순 dfs로 하면 된다
