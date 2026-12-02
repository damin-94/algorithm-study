# 11장 7~9쪽 - 최소 개수 거스름돈 만들기

def coinChange(money, coins):

    count = 0

    for coin in coins:
        num = money // coin
        count += num
        money %= coin

        if num > 0:
            print(coin, "원:", num, "개")

    return count


# PPT 8쪽 예제
coins = [500, 100, 50, 10]
print("동전 개수:", coinChange(800, coins))

# PPT 9쪽 반례
print("\n400원짜리 동전이 추가된 경우")
coins = [500, 400, 100, 50, 10]
print("동전 개수:", coinChange(800, coins))