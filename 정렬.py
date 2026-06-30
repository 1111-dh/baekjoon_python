score =[]
while True:
    a=int(input())
    if a==-1: break
    score.append(a)

score.sort(reverse=True)
b=0
for i in score:
    b+=1
    print(b,i)