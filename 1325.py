import sys
from collections import deque

input = sys.stdin.readline

n, m = map(int, input().split())

G = [[] for _ in range(n + 1)]
tmp = [0] * (n + 1)

for _ in range(m):
    a, b = map(int, input().split())
    G[b].append(a)

def bfs(start):
    count = 0
    que = deque([start])
    visited = [False] * (n + 1)
    visited[start] = True
    
    while que:
        curr = que.popleft()
        count += 1
        for node in G[curr]:
            if not visited[node]:
                visited[node] = True
                que.append(node)
    return count

# 모든 정점에 대해 BFS 수행
for i in range(1, n + 1):
    tmp[i] = bfs(i)

Max = max(tmp)
for i in range(1, n + 1):
    if tmp[i] == Max:
        print(i, end=" ")