#실버2 - dfs 와 bfs

import sys
from collections import deque
input = lambda: sys.stdin.readline().rstrip()

n, m, v = map(int, input().split())

vertex = {p:[] for p in range(1,n+1)}
visit = {v}
q = deque()
dfs = [v]
bfs = [v]

for i in range(m):
    start, end = map(int, input().split())
    vertex[start].append(end)
    vertex[end].append(start)

for j in range(1,n+1):
    vertex[j].sort()

q.extend(vertex[v][::-1])
while q:
    target = q.pop()
    if target not in visit:
        dfs.append(target)
        visit.add(target)
        q.extend(vertex[target][::-1])


q.extend(vertex[v])
visit = {v}
while q:
    target = q.popleft()
    if target not in visit:
        bfs.append(target)
        visit.add(target)
        q.extend(vertex[target])

print(*dfs)
print(*bfs)

#양방향 간선의 서로의 dict에 다 기록해줘야한다 

#더 발전할 지점 : 
# 1. 같은 코드는 함수로 분리한다
# 2. bfs는 큐에 넣을때 미리 방문 처리한다
#     -> 큐에 들어가면 이미 방문으로 처리 돼서 visit으로 거를 수 있는 게 더 많아진다
# 3. 정점 개수가 N개라 리스트를 이중 리스트를 써서 정점의 이름을 인덱스로 
#     쓰면 더 빠르게 접근할 수 있다. 