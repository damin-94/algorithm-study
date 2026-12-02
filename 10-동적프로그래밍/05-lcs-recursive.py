# 10장 30~34쪽 - LCS (Recursive version)

X = "GOOD MORNING."
Y = "GUTEN MORGEN."


def LCS(m, n):

    if m == 0 or n == 0:
        return 0

    elif X[m-1] == Y[n-1]:
        return LCS(m-1, n-1) + 1

    else:
        return max(LCS(m-1, n), LCS(m, n-1))


# 테스트 코드
m = len(X)
n = len(Y)

print("LCS length:", LCS(m, n))