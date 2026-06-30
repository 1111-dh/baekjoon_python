import sys
input = sys.stdin.readline

n=int(input())
mush = list(map(int,input().split()))
dp=[0]*n

for i in range(n):
    j=i-1
    while(j>=0):
        if mush[i]>=mush[j]:
            dp[i]+=dp[j]+1
            j-=dp[j]
        else:
            break
        j-=1
        
print(*dp)