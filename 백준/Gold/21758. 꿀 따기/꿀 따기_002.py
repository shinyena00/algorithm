#골드 5 - 꿀따기

import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
 
step = list(map(int, input().split()))
prefix = [0] * (n+1)
for i in range(1, n+1):
    prefix[i] = step[i-1] + prefix[i-1]
best = 0

for i in range(1, n-1):
    #벌집이 0에 있을 때
    temp = prefix[n-1] + prefix[i]- step[i]
    best = best if best > temp else temp
    #벌집이 제일 오른쪽에 있을 때 
    temp = prefix[n] - prefix[1] + prefix[n] - prefix[i+1] - step[i]
    best = best if best > temp else temp

m = step.index(max(step))

temp = prefix[m+1] - prefix[1] + prefix[n-1] - prefix[m]
best = best if best > temp else temp

print(best)

#모두 다 탐색하기 보다 일단 일반적인 규칙을 찾으려하기
#sum을 prefix로 표현하기 sum(step[a:b]) = prefix[b] - prefix[a]