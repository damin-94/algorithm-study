# 9장 12쪽 - 거듭제곱 계산하기 (반복문)
# 핵심 아이디어: base를 exp번 반복하여 곱한다.
# 시간복잡도: O(n)

def Power(base, exp):

    result = 1
    for _ in range(exp):
        result *= base
    return result


# 테스트 코드
print(Power(2, 8))
print(Power(5, 3))
print(Power(3, 0))