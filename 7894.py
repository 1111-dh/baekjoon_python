import sys
import math
input=sys.stdin.readline

t=int(input())
for _ in range(t):
    n=int(input())
    answer=0
    for i in range(2,n+1):
        answer+=math.log10(i)
    print(int(answer)+1)
    