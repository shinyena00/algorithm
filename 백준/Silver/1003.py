#실버3 - 피보나치 함수

import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
fiblist = [(1,0), (0,1)]

def fib_step(num, fiblist):
    if(len(fiblist) < num):
        fib_step(num-1, fiblist)
    a, b = fiblist[num-1], fiblist[num-2]
    fiblist.append((a[0] + b[0], a[1] + b[1]))
    return

def fib(num, fiblist):
    if len(fiblist) > num:
        return fiblist[num]
    else:
        fib_step(num, fiblist)
        return fiblist[num]
    
        

for i in range(n):
    target = int(input())
    result = fib(target,fiblist)
    print(*result)

#튜플끼리는 바로 더하면 그냥 원소가 늘어나게 된다 -> 튜플 안의 요소를 각자 더해줘야함