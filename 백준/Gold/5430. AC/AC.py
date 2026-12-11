
#골드 5 - AC

import sys
from collections import deque

input = lambda: sys.stdin.readline().rstrip()

n = int(input())

for i in range(n):
    errorflag = False
    ins = input()
    num = int(input())
    target = input()
    q = deque(target[1:-1].split(',')) if target != '[]' else deque()

    reverse = False
    for step in ins:
        if step == "R":
            reverse = True if not reverse else False
        else:
            if not q:
                errorflag = True
            else:
                if reverse:
                    q.pop()
                else:
                    q.popleft()

    if errorflag:
        print('error')
    else:
        print(f"[{(',').join(reversed(q) if reverse else q)}]")

#split 하는 방법 -> else 처리해줘야하는 거 주의
#join 함수에 deque도 바로 넣을 수 있음 
#시간을 위해서 직접하는 게 아니라 flag 처리만 해주는 것
#flag로 처리했으면 출력할 때 주의할 것
#q.reverse 는 None 반환하는 것에 주의