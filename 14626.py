n=list(input())
result=0
for i in range(len(n)-1):
    if n[i] != '*':
        result += (int(n[i])*(3 if i%2==1 else 1))
    else: temp=(3 if i%2==1 else 1)
result+=int(n[-1])
for i in range(10):
    if (result+i*temp)%10 == 0:
        print(i)
        break