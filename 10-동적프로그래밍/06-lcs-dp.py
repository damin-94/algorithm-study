# 10장 35~42쪽 - LCS (Dynamic Programming)

def LCS(X, Y):

    # Find the length of the strings
    m = len(X)
    n = len(Y)

    # Declare the array for storing the dp values
    dp = [[None]*(n+1) for i in range(m+1)]

    # Build the dp table in bottom-up fashion
    for i in range(m+1):
        for j in range(n+1):
            if i == 0 or j == 0:
                dp[i][j] = 0
            elif X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    return dp[m][n]


# 테스트 코드
X = "GOOD MORNING."
Y = "GUTEN MORGEN."

print("LCS length:", LCS(X, Y))