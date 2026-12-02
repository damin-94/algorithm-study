# 11장 15~23쪽 - 0/1 Knapsack Problem


def knapsack(M, w, b):

    n = len(w)
    B = [[0]*(M+1) for k in range(n+1)]

    for k in range(1, n+1):
        for j in range(M+1):

            if w[k-1] > j:
                B[k][j] = B[k-1][j]

            else:
                B[k][j] = max(B[k-1][j],
                              B[k-1][j-w[k-1]] + b[k-1])

    return B[n][M]


# 테스트 코드
M = 10
w = [3, 5, 3, 4]
b = [15, 20, 9, 14]

print("최대 이익:", knapsack(M, w, b))