import sys
from collections import deque
input=sys.stdin.readline

n,k=map(int,input().split())
visit=[-1]*100001
que=deque()
que.append(n)
visit[n]=0
while que:
    node=que.popleft()
    if node == k:
        print(visit[node])
        break
    else:
        i=node*2
        if 0<=i<=100000 and (visit[i]==-1 or visit[i]>visit[node]):
            visit[i]=visit[node]
            que.appendleft(i)  
        i=node+1
        if 0<=i<=100000 and visit[i]==-1:
            visit[i]=visit[node]+1
            que.append(i)
        i=node-1
        if 0<=i<=100000 and visit[i]==-1:
            visit[i]=visit[node]+1
            que.append(i)