# 9장 15쪽 - 분할정복을 이용한 거듭제곱 계산

def Power(base, exp):

    if exp == 1:
        return base
    if exp == 0:
        return 1

    base2 = Power(base, exp//2)
    if exp % 2 == 0:
        return base2 * base2
    else:
        return base2 * base2 * base


# 테스트 코드
print(Power(2, 8))
print(Power(5, 12))
print(Power(5, 19))