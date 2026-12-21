import sys
from collections import deque

input = sys.stdin.readline

board = [[0] * 100 for i in range(100)]

t = int(input())

def color(x,y):
    for i in range(x,x+10):
        for j in range(y,y+10):
            board[i][j] = 1

for i in range(t):
    x,y = map(int, input().split())
    color(x,y)

answer = 0
for row in board:
    answer += sum(row)

print(answer)