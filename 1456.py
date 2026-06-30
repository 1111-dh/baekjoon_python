import sys
input = sys.stdin.readline

a,b=map(int,input().split())
answer=0

prime=[False,False]+[True]*int(b**0.5)
for i in range(2,int(b**0.5)+1):
    if prime[i]:
        for j in range(2,48):
            if a<=i**j<=b:
                answer+=1
            elif i**j>b:
                break
        for j in range(i,int(b**0.5)+1,i):
            prime[j]=False

print(answer)