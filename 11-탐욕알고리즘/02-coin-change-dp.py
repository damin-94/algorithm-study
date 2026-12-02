# 11장 10쪽 - 거스름돈 (Dynamic Programming)

def coinChange(n):

    coin = [0, -1, 1, -1, 2, 1]

    for i in range(6, n+1):

        if coin[i-2] == -1:
            coin.append(coin[i-5] + 1)

        elif coin[i-5] == -1:
            coin.append(coin[i-2] + 1)

        else:
            coin.append(min(coin[i-2], coin[i-5]) + 1)

    return coin[n]


# 테스트 코드
for n in range(1, 16):
    print(n, "원:", coinChange(n))