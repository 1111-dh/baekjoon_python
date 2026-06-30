import sys
input=sys.stdin.readline

n=int(input())
word=[input().rstrip() for _ in range(n)]
length=len(word[0])

answer=0
for i in range(n):
    for j in range(length):
        if 