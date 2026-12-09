#input = open("./input1.txt", "r").readline

N = int(input()) # 계란 수
eggs = [list(map(int, input().split())) for _ in range(N)]


answer = 0
def dfs(idx):
    global answer

    if idx == N:
        cnt = 0
        for i in range(N):
            if eggs[i][0] <= 0:
                cnt += 1
        answer = max(answer, cnt)
        return


    # 손에 든 계란이 깨져 있음
    if eggs[idx][0] <= 0:
        dfs(idx+1)
        return

    exit = True # 종료
    for i in range(N):
        if (i == idx) or (eggs[i][0] <= 0): continue
        exit = False
        eggs[idx][0] -= eggs[i][1]
        eggs[i][0] -= eggs[idx][1]
        dfs(idx+1)
        # 백트래킹
        eggs[idx][0] += eggs[i][1]
        eggs[i][0] += eggs[idx][1]
    if exit: dfs(idx + 1)
dfs(0)
print(answer)