import sys
sys.setrecursionlimit(10**6)
input = sys.stdin.readline

def dfs(x,y):
    if a[x][y]=='P': 
        global cnt
        cnt+=1
    a[x][y]='X'
    for dx,dy in delta:
        nx,ny=x+dx,y+dy
        if 0<=nx<n and 0<=ny<m and a[nx][ny]!='X':
            dfs(nx,ny)
            

n,m=map(int,input().split())
a=[list(input().rstrip()) for _ in range(n)]
cnt=0
delta=[(-1,0),(1,0),(0,-1),(0,1)]

for i in range(n):
    for j in range(m):
        if a[i][j]=='I':
            dfs(i,j)
            break
print('TT' if cnt==0 else cnt)