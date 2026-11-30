# 9장 27~28쪽 - 투에-모스 문자열

def ThueMorse(idx):

    morse = [0, 1]
    j = 2
    while j <= idx:
        morse += [1-x for x in morse]
        j *= 2

    return morse[idx]


# 테스트 코드
for idx in range(16):
    print(ThueMorse(idx), end=" ")