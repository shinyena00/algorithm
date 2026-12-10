#실버4 - 나는야 포켓몬 마스터 이다솜

import sys
input = lambda: sys.stdin.readline().rstrip()

n, m = map(int, input().split())

pmlist = []
pmdict = {}


for i in range(1, n+1):
    name = input()
    pmlist.append(name)
    pmdict[name] = i

for j in range(m):
    target = input()
    if target.isdigit():
        print(pmlist[int(target)-1])
        continue
    print(pmdict[target])

#하나의 자료형으로 잘해볼 생각보다 여러개를 써도 된다는 생각을 가지자
# -> 어떤 게 O(n)이 걸리는지에 대한 생각을 하자