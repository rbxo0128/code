import sys
input = sys.stdin.readline

k,l,n = map(int,input().split())

arr = list(map(int,input().strip()))

answer = []
onhuman = False
human_cnt = 0
flush_cnt = 0
for i in range(n):
    if not onhuman:
        if arr[i] == 1:
            human_cnt += 1
            if human_cnt >= k:
                onhuman = True

        else:
            human_cnt = 0
    else:
        if arr[i] == 0:
            flush_cnt += 1
            if flush_cnt >= l:
                answer.append(i+1)
                onhuman = False
                human_cnt = 0
                flush_cnt = 0

        else:
            flush_cnt = 0

if onhuman:
    answer.append(n+l-flush_cnt)

if not answer:
    print("NIKAD")

else:
    for x in answer:
        print(x)
