import sys
input = sys.stdin.readline

n,m = map(int, input().split())
t = int(input())

left=1
right=m
answer=0

for i in range(t):
    apple=int(input())

    if apple > right:
        tmp=apple-right
        answer+=tmp
        left+=tmp
        right+=tmp
    elif apple < left:
        tmp=left-apple
        answer+=tmp
        left-=tmp
        right-=tmp

print(answer)