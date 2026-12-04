import sys
input = sys.stdin.readline

class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next =None

    def setprev(self,a):
        self.prev = a

    def setnext(self,b):
        self.next= b

arr = list(input().strip())

head = Node(None)
tmp = head
for word in arr:
    a = Node(word)
    a.setprev(tmp)
    if tmp:
        tmp.setnext(a)
    tmp = a

cur = tmp
m = int(input())

for i in range(m):
    x = list(input().split())
    if len(x) == 1:
        if x[0] == "L":
            if cur.prev:
                cur = cur.prev
        elif x[0] == "D":
            if cur.next:
                cur = cur.next

        else:
            if cur.prev:
                a = cur.next
                b = cur.prev

                b.next = a

                if a:
                    a.prev = b

                cur =b
    else:
        new = Node(x[1])

        a = cur.next
        cur.next = new
        new.next = a
        new.prev = cur

        if a:
            a.prev = new

        cur = new

result = []
tmp = head.next

while tmp:
    result.append(tmp.data)
    tmp = tmp.next

print("".join(result))