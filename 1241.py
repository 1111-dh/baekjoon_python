import sys
input=sys.stdin.readline

n=int(input())
arr=[int(input()) for _ in range(n)]
check=[0]*(max(arr)+1)
result=[0]*n
for i in arr: check[i]+=1

for i in range(n):
    k=1
    while k**2 <= arr[i]:
        if arr[i]%k==0:
            if k**2!=arr[i]: result[i]+=check[k]+check[arr[i]//k]
            else: result[i]+=check[k]
        k+=1

for i in result:
    print(i-1)