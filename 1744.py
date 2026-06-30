import sys
input=sys.stdin.readline

n=int(input())
positive, negative= [],[]
max_sum = 0

for _ in range(n):
    tmp = int(input())
    if tmp > 1: positive.append(tmp)
    elif tmp == 1: max_sum += 1 
    else: negative.append(tmp)

positive.sort(reverse=True)
negative.sort()

#양수
tmp=len(positive)
if tmp%2: 
    max_sum+=positive[-1]
    tmp-=1
for i in range(0, tmp, 2):
    max_sum += positive[i] * positive[i+1] 

#음수
tmp=len(negative)
if tmp%2: 
    max_sum+=negative[-1]
    tmp-=1
for i in range(0, tmp, 2):
    max_sum += negative[i] * negative[i+1] 

print(max_sum)