# 9장 29~30쪽 - 분할정복 투에-모스 문자열

def ThueMorse(idx):

    if idx == 0: return 0
    if idx == 1: return 1

    if idx % 2 == 0:
        return ThueMorse(idx//2)
    else:
        return 1-ThueMorse(idx//2)


# 테스트 코드
for idx in range(16):
    print(ThueMorse(idx), end=" ")