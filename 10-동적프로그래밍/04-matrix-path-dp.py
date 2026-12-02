# 10장 26~29쪽 - 경로찾기 문제 (Dynamic Programming)

m = [
    [6, 7, 12, 5],
    [5, 3, 11, 18],
    [7, 17, 3, 3],
    [8, 10, 14, 9]
]


def matrixPath(n):

    c = [[0] * (n+1) for _ in range(n+1)]

    c[1][1] = m[0][0]

    for i in range(2, n+1):
        c[i][1] = m[i-1][0] + c[i-1][1]

    for j in range(2, n+1):
        c[1][j] = m[0][j-1] + c[1][j-1]

    for i in range(2, n+1):
        for j in range(2, n+1):
            c[i][j] = m[i-1][j-1] + min(c[i-1][j], c[i][j-1])

    for i in range(1, n+1):
        print(c[i][1:])

    return c[n][n]


# 테스트 코드
print("최소 비용:", matrixPath(4))