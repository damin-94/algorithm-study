# 11장 11~14쪽 - Fractional Knapsack Problem

def fractionalKnapsack(M, w, b):

    n = len(w)
    items = sorted(range(n),
                   key=lambda i: b[i]/w[i],
                   reverse=True)

    benefit = 0

    for i in items:

        if M >= w[i]:
            M -= w[i]
            benefit += b[i]
        else:
            benefit += b[i] * M/w[i]
            break

    return benefit


# 테스트 코드
M = 10
w = [3, 5, 3, 4]
b = [15, 20, 9, 14]

print("최대 이익:", fractionalKnapsack(M, w, b))