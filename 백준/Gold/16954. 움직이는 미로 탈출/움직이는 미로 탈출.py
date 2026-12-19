import sys
from collections import deque

input = sys.stdin.readline

board = deque()

for i in range(8):
    board.append(list(input().strip()))

queue = deque()
queue.append((7,0))

if board[7][0] == "#":
    print(0)
    sys.exit()

dirx = [-1,0,1]
diry = [-1,0,1]

for i in range(7):
    new_queue = deque()
    visited = set()
    while queue:
        x,y = queue.popleft()
        for dx in dirx:
            for dy in diry:
                sx,sy = x+dx,y+dy
                if 0<=sx<8 and 0<=sy<8 and board[sx][sy] == "." and (sx,sy) not in visited:
                    if 0 < sx and board[sx-1][sy] == "#":
                        continue

                    visited.add((sx,sy))
                    new_queue.append((sx,sy))

    if not new_queue:
        print(0)
        sys.exit()

    board.pop()
    board.appendleft(["."]*8)

    queue = new_queue

print(1)

