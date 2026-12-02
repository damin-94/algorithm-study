# 10장 10쪽 - 피보나치 수열 Tabulation

def Fibonacci(n):

    if n <= 1:
        return n

    FT = [0] * (n+1)
    FT[1] = 1

    for i in range(2, n+1):
        FT[i] = FT[i-1] + FT[i-2]

    return FT[n]


# 테스트 코드
print(Fibonacci(10))
print(Fibonacci(20))
print(Fibonacci(30))