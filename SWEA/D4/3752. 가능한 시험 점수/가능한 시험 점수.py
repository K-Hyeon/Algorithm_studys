T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    arr = list(map(int, input().split()))
    
    answer = [0]
    temp = [0]
    for i in range(N):
        for j, val in enumerate(answer):
            temp.append(arr[i] + answer[j])
        answer = list(set(temp))
    print(f'#{test_case} {len(answer)}')