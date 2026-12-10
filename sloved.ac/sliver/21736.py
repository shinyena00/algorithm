#헌내기는 친구가 필요해 - 실버2

import sys
input = lambda: sys.stdin.readline().rstrip()

n, m = map(int, input().split())
pos = []

for i in range(n):
    pos.append(input())
    if 'I' in pos[i]:
        doyeon = (i, pos[i].index('I'))
step = [(0,1), (1,0), (-1, 0), (0,-1)]

stack = [(doyeon[0] + x, doyeon[1] + y) for x, y in step if (doyeon[0] + x >= 0 and doyeon[0] + x < n) and (doyeon[1] + y >= 0 and doyeon[1] + y < m) and pos[doyeon[0] + x][doyeon[1] + y] != 'X']
count = 0
visit = {doyeon}

while stack:
    target = stack.pop()
    if target not in visit:
        visit.add(target)
        targetx, targety = target
        if pos[targetx][targety] == 'P':
            count += 1
        stack.extend([(targetx + x, targety + y) for x, y in step if (targetx + x >= 0 and targetx + x < n) and (targety + y >= 0 and targety + y < m) and pos[targetx + x][targety + y] != 'X'])

print(count if count > 0 else 'TT')

#x와 y를 바꿔서 표기함 -> 하지만 맞으니까 그냥 두겟음..