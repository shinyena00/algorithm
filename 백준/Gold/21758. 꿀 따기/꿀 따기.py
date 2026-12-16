#골드 5 - 꿀따기

import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
 
step = list(map(int, input().split()))

best = 0

for i in range(1, n-1):
    #벌집이 0에 있을 때
    temp = sum(step[0:n-1]) + sum(step[0:i]) - step[i]
    best = best if best > temp else temp
    #벌집이 제일 오른쪽에 있을 때 
    temp = sum(step[1:n]) + sum(step[i+1:n]) - step[i]
    best = best if best > temp else temp

m = step.index(max(step))

temp = sum(step[1:m+1]) + sum(step[m:n-1])
best = best if best > temp else temp

print(best)

#모두 다 탐색하기 보다 일단 일반적인 규칙을 찾으려하기