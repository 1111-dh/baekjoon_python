n=int(input())
hei=list(map(int,input().split()))
s=list(map(int,input().split()))
hei.sort(reverse=True)
for i in s: print(hei[i], end=" ")
    
