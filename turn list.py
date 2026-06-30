lst=[list(map(int,input().split())) for _ in range(4)]
answer=[[0]*4 for _ in range(4)]
for i in range(4):
    for j in range(4):
        answer[j][4-i-1]=lst[i][j]
for i in answer: print(*i)