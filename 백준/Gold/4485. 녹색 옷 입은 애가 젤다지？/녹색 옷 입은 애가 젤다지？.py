#input = open("./input1.txt", "r").readline
from collections import deque

dx = [0, 0, 1, -1]
dy = [1, -1, 0, 0]
test_case = 0
while True:
    test_case += 1
    N = int(input()) # 동굴의 크기
    if N == 0: break
    graph = [list(map(int, input().split())) for _ in range(N)]
    visit = [[1e9]*N for _ in range(N)]
    visit[0][0] = graph[0][0]
    queue = deque([(0, 0)])
    while queue:
        x, y = queue.popleft()
        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            if (0 <= nx < N) and (0 <= ny < N):
                if visit[x][y]+graph[nx][ny] < visit[nx][ny]:
                    visit[nx][ny] = visit[x][y]+graph[nx][ny]
                    queue.append((nx, ny))
                else:
                    continue
    print(f"Problem {test_case}: {visit[N-1][N-1]}")