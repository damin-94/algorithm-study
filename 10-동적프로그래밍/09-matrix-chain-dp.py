# 10장 54~57쪽 - Matrix-Chain Multiplication


p = [4, 5, 9, 8, 10, 100, 5]


def matrixChain(n):

    m = [[0]*(n+1) for i in range(n+1)]

    for i in range(1, n+1):
        m[i][i] = 0

    for r in range(1, n):
        for i in range(1, n-r+1):
            j = i+r

            m[i][j] = min(
                m[i][k] + m[k+1][j] + p[i-1]*p[k]*p[j]
                for k in range(i, j)
            )

    return m[1][n]


# 테스트 코드
print("최소 곱셈 횟수:", matrixChain(6))