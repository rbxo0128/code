from collections import deque
import sys

input = sys.stdin.readline

T = int(input())

directions = [(1,0),(-1,0),(0,1),(0,-1)]

def BFS(i,j,visited,arr):
    queue = deque()
    queue.append((i,j))
    visited[i][j] = True

    while queue:
        x,y = queue.popleft()
        for dx,dy in directions:
            sx,sy = x+dx,y+dy
            if 0<=sx<n and 0<=sy<m and arr[sx][sy] == "#" and not visited[sx][sy]:
                queue.append((sx,sy))
                visited[sx][sy] = True

for _ in range(T):
    n,m = map(int, input().split())

    arr = []
    for i in range(n):
        arr.append(list(input().strip()))

    visited = [[False] * m for i in range(n)]

    answer = 0
    for i in range(n):
        for j in range(m):
            if arr[i][j] == "#" and not visited[i][j]:
                BFS(i,j,visited,arr)
                answer += 1

    print(answer)