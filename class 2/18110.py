import sys
input=sys.stdin.readline

n=int(input())
dif=sorted([int(input()) for _ in range(n)])
d=round(n*0.15+0.00000001)
print(0 if n==0 else round(sum(dif[d:n-d])/(n-d*2)+0.00000001))