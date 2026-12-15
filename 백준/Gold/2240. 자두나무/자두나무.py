T, W = map(int, input().split())
graph = [int(input()) for _ in range(T)]
dp = [[0] * (W + 1) for _ in range(T + 1)]

for t in range(1, T + 1):
    for w in range(min(t, W) + 1):
        position = w % 2 + 1
        if w == 0:
            dp[t][w] = dp[t-1][w]
        else:
            dp[t][w] = max(dp[t-1][w], dp[t-1][w-1])
        if graph[t-1] == position: dp[t][w] += 1
print(max(dp[T]))