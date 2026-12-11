#실버2 - 연결요소의 개수

import sys
input = lambda: sys.stdin.readline().rstrip()

n, m = map(int, input().split())

vertex = [[] for _ in range(n+1)]
count = 0
visit = set()
stack = []

for i in range(m):
    start, end = map(int, input().split())
    vertex[start].append(end)
    vertex[end].append(start)

while len(visit) < n:
    for i in range(1, n+1):
        if i not in visit:
            stack.append(i)
            break
        
    count += 1

    while stack:
        target = stack.pop()
        if target not in visit:
            stack.extend(vertex[target])
            visit.add(target)

print(count)