import sys
import math

input = sys.stdin.readline

n,m = map(int,input().split())

p,o = float("inf"),float('inf')
for i in range(m):
    x,y = map(int, input().split())
    p = min(x,p)
    o = min(o,y)
    

print(min(n*o, n//6*p + n%6*o, math.ceil(n/6)*p))