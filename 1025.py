# n,m=map(int,input().split())
# a=[0]*n
# for i in range(n): a[i]=input()
# num,tmp=[],''
# for i in range(n): #열의 공차
#     for j in range(m): #행의 공차
#         for k in range(0,n,i if i!=0 else 10):
#             for l in range(0,m,j if j!=0 else 10): tmp+=(a[k][l])
#             if (int(tmp)**0.5)%1==0: num.append(int(tmp))
#             tmp=''
#         for k in range(n-1,-1,-i if i!=0 else -10):
#             for l in range(m-1,-1,-j if j!=0 else -10): tmp+=(a[k][l])
#             if (int(tmp)**0.5)%1==0: num.append(int(tmp))
#             tmp=''
#         for k in range(0,n,i if i!=0 else 10):
#             for l in range(m-1,-1,-j if j!=0 else -10): tmp+=(a[k][l])
#             if (int(tmp)**0.5)%1==0: num.append(int(tmp))
#             tmp=''
#         for k in range(n-1,-1,-i if i!=0 else -10):
#             for l in range(0,m,j if j!=0 else 10): tmp+=(a[k][l])
#             if (int(tmp)**0.5)%1==0: num.append(int(tmp))
#             tmp=''

# print(-1 if len(num)==0 else max(num))

def find_largest_square(n, m, a):
    result = -1
    for x in range(n):
        for y in range(m):
            for dx in range(-n+1, n):
                for dy in range(-m+1, m):
                    if dx == 0 and dy == 0:
                        num = int(a[x][y])
                        if int(num**0.5)**2 == num:
                            result = max(result, num)
                        continue

                    num = ''
                    nx, ny = x, y
                    while 0 <= nx < n and 0 <= ny < m:
                        num += a[nx][ny]
                        num_int = int(num)
                        if int(num_int**0.5)**2 == num_int:
                            result = max(result, num_int)
                        nx += dx
                        ny += dy

    return result

n, m = map(int, input().split())
a = [input() for _ in range(n)]
print(find_largest_square(n, m, a))

#기존 코드 문제점 : 가독성, 중복 코드, 시간복잡도, 시작지점이 0이 아닐수도 있음
