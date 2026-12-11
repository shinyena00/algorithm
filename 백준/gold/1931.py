#골드 5 - 회의실 배정

import sys

input = lambda: sys.stdin.readline().rstrip()

n = int(input())
count = 1
time = []

for i in range(n):
    start, end = map(int, input().split())
    time.append((start, end))

time.sort(key=lambda p : (p[1], p[0]))
i = 0

while i < n:
    for j in range(i+1, n+1):
        if j == n:
            i = n
            break
        if time[j][0] >= time[i][1]:
            i = j
            count += 1
            break

print(count)

# 그리디에 대해 경우의 수를 따져가며 잘 고민해볼 것 - 단순히 구할 수 있는 구조가 뭔지 생각해보기
# 정렬을 할 때는 같은 것이 나올 수 있는 경우를 모두 처리해줄 것 