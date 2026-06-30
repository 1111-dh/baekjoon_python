import sys
input = sys.stdin.readline

n=int(input())
fruit=list(map(int,input().split()))
Max=0
check=[0]*10
types=0
left=0

for right in range(n):    
    if check[fruit[right]]==0:
        types+=1
    check[fruit[right]]+=1
    
    while types>2:
        check[fruit[left]]-=1
        if check[fruit[left]]==0:
            types-=1
        left+=1    
            
    Max=max(Max,right-left+1)
    
print(Max)
        