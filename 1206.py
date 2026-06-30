import sys
input=sys.stdin.readline

def check(bru, avg):
    tmp=0
    m=bru*avg
    M=bru*(avg+0.001)
    for k in range(int(m),int(M)+1):
        if m<=k<=M:
            return 1
            
            
            
n=int(input())
score=[int(input()) for _ in range(n)]
i,tmp=0,0
while True:
    i+=1
    tmp=0
    for j in score:
        if check(i,j):
            tmp+=1
    if tmp==n:
        break
