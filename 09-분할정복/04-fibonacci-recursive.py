# 9장 19쪽 - 피보나치 수

def Fibonacci(n):

    if n == 0: return 0
    if n == 1 or n == 2: return 1

    return Fibonacci(n-1) + Fibonacci(n-2)


# 테스트 코드
for n in range(15):
    print(Fibonacci(n), end=" ")