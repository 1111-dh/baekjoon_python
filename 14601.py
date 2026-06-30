k=int(input())
n=2**k
y,x=map(int,input().split())
mino=[[0]*n for _ in range(n)]
mino[x-1][y-1]=-1
tile_num = 0

def check(T,x1,x2,y1,y2):
    for i in range(x1,x2):
        for j in range(y1,y2):
            if T[i][j]!=0: return False
    return True

def tromino(T,n,x,y):
    if n==1: return
    global tile_num
    tile_num+=1
    n=n//2
    x-=n
    y-=n
    
    delta=[(0,0),(0,1),(1,0),(1,1)]
    check_list=[0]*4
    check_list[0]=check(T, x-n, x, y-n, y)
    check_list[1]=check(T, x-n, x, y, y+n)
    check_list[2]=check(T, x, x+n, y-n, y)
    check_list[3]=check(T, x, x+n, y, y+n)
    
    for i in range(4):
        if check_list[i]:
            T[x+delta[i][0]-1][y+delta[i][1]-1]=tile_num
          
    tromino(T,n,x,y)
    tromino(T,n,x,y+n)
    tromino(T,n,x+n,y)
    tromino(T,n,x+n,y+n)

tromino(mino,n,n,n)
for i in range(n):
    for j in range(n-1):
        print(mino[i][j], end=" ")
    if i!=n-1: print(mino[i][-1])
    else: print(mino[i][-1],end="")   