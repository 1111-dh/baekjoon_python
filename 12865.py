import sys
input = sys.stdin.readline

def knapsack(N, K, items):
    dp = [0] * (K + 1)
    for w, v in items:
        for weight in range(K, w - 1, -1):
            dp[weight] = max(dp[weight], dp[weight - w] + v)
    return dp[K]

n, k = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(n)]
print(knapsack(n, k, items))
