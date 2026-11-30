# 9장 24~26쪽 - 행렬을 이용한 피보나치 수 계산

import numpy as np


def matrix_Multiply(A, B):
    res = np.matmul(np.array(A), np.array(B))
    return res.tolist()


def matrix_Power(A, n):

    if n > 1:
        A = matrix_Power(A, n//2)
        A = matrix_Multiply(A, A)

        if n % 2:
            B = [[1, 1], [1, 0]]
            A = matrix_Multiply(A, B)

    return A


def Fibonacci(n):

    if n == 0: return 0
    if n == 1 or n == 2: return 1

    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n-1)
    return Y[0][0]


# 테스트 코드
print(Fibonacci(10))
print(Fibonacci(20))
print(Fibonacci(30))