import sys
input = sys.stdin.readline

n = int(input())

lst = []

for _ in range(n):
    str = input().split()
    
    if(str[0] == "push"):
        lst.append(str[1])
    elif(str[0] == "pop"):
        if not lst:
            print(-1)
        else:
            print(lst.pop())
    elif(str[0] == "size"):
        print(len(lst))
    elif(str[0] == "empty"):
        if not lst:
            print(1)
        else:
            print(0)
    elif(str[0] == "top"):
        if not lst:
            print(-1)
        else:
            print(lst[-1])
