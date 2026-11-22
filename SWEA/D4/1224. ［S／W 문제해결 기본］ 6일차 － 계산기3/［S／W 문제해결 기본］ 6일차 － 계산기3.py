T = 10
for test_case in range(1, T + 1):
    N = int(input())
    arr = input()
    stack = []
    result = []
    priority = {'+': 1, '*': 2, '(': 0}

    for i in arr:
        if i.isdigit():
            result.append(i)
        elif i == '(':
            stack.append(i)
        elif i == ')':
            while stack[-1] != '(':
                result.append(stack.pop())
            stack.pop()
        else:
            while stack and priority[stack[-1]] >= priority[i]:
                result.append(stack.pop())
            stack.append(i)
    while stack:
        result.append(stack.pop())

    stack = []
    for i in result:
        if i.isdigit():
            stack.append(int(i))
        else:
            b = stack.pop()
            a = stack.pop()
            if i == '+':
                stack.append(a + b)
            else:
                stack.append(a * b)
    print(f"#{test_case} {stack[0]}")