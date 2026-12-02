# 10장 23~24쪽 - 경로찾기 문제 (재귀 방식)

m = [
    [6, 7, 12, 5],
    [5, 3, 11, 18],
    [7, 17, 3, 3],
    [8, 10, 14, 9]
]


def matrixPath(i, j):

    if i == 1 and j == 1:
        return m[i-1][j-1]

    elif i == 1:
        return matrixPath(1, j-1) + m[i-1][j-1]

    elif j == 1:
        return matrixPath(i-1, 1) + m[i-1][j-1]

    else:
        return min(matrixPath(i-1, j),
                   matrixPath(i, j-1)) + m[i-1][j-1]


# 테스트 코드
print(matrixPath(4, 4))