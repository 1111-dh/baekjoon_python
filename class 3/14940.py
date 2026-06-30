import sys
from collections import deque
input=sys.stdin.readline
dx=[0,1,0,-1]
dy=[1,0,-1,0]

def bfs(x,y):
    que=deque()
    que.append([x,y])
    while que:
        x,y=que.popleft()
        for i in range(4):
            nx=x+dx[i]
            ny=y+dy[i]
            if 0<=nx<m and 0<=ny<n and mmap[ny][nx]==1:   
                if visit[ny][nx]==-1 or visit[ny][nx]>visit[y][x]+1:
                    visit[ny][nx]=visit[y][x]+1
                    que.append([nx,ny])     
              
n,m=map(int,input().split())
mmap=[list(map(int,input().split())) for _ in range(n)]
visit=[[-1]*m for _ in range(n)]

for i in range(n):
    for j in range(m):
        if mmap[i][j]==2:
            target_x,target_y=j,i
            visit[i][j]=0
        if mmap[i][j]==0:
            visit[i][j]=0
bfs(target_x,target_y)

for i in range(n):
    print(*visit[i])

