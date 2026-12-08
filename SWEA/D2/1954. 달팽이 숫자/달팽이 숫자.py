T = int(input())

for test_case in range(1, T + 1):
    n = int(input())
    snail = [[0] * n for _ in range(n)]

    # 우 하 좌 상
    dx = [1, 0, -1, 0]
    dy = [0, 1, 0, -1]
    flag = 0
    i, j = 0, 0

    for sn in range(1, n * n + 1):
        snail[i][j] = sn

        if sn == n * n:
            break

        # 현재 방향으로 이동할 다음 위치
        ni = i + dy[flag]
        nj = j + dx[flag]

        # 범위를 벗어나거나 이미 채워진 칸이면 방향 전환
        if ni < 0 or ni >= n or nj < 0 or nj >= n or snail[ni][nj]:
            flag = (flag + 1) % 4

        i += dy[flag]
        j += dx[flag]

    print(f"#{test_case}")
    for row in snail:
        print(*row)