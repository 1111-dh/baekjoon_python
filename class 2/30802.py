import sys
input = sys.stdin.readline

n=int(input())
a=list(map(int,input().split()))
t,p=map(int,input().split())

re=0
for i in a:
    re+=i//t if i%t==0 else i//t+1
    
print(re)
print(n//p, n%p)