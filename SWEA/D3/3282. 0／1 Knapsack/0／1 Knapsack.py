T = int(input())
for test_case in range(1, T + 1):
    N, K = map(int, input().split())
    dp = [0] * (K + 1)
    for _ in range(N):
        V, C = map(int, input().split())
        for j in range(K, V - 1, -1):
            dp[j] = max(dp[j], dp[j - V] + C)
    print(f"#{test_case} {dp[K]}")