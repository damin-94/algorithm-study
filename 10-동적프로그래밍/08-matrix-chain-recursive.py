# 10장 49~53쪽 - Matrix-Chain Multiplication

p = [4, 5, 9, 8, 10, 100, 5]


def rMatrixChain(i, j):

    if i == j:
        return 0

    minimum = float('inf')

    for k in range(i, j):
        q = rMatrixChain(i, k) + rMatrixChain(k+1, j) \
            + p[i-1]*p[k]*p[j]

        if q < minimum:
            minimum = q

    return minimum


# 테스트 코드
print("최소 곱셈 횟수:", rMatrixChain(1, 6))