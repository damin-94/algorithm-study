# 11장 36~49쪽 - Huffman Coding

import heapq
from collections import Counter


def huffman(text):

    freq = Counter(text)
    heap = [(f, ch, ch) for ch, f in freq.items()]
    heapq.heapify(heap)

    # Huffman Tree 생성
    while len(heap) > 1:

        f1, ch1, left = heapq.heappop(heap)
        f2, ch2, right = heapq.heappop(heap)

        heapq.heappush(heap,
                       (f1+f2, min(ch1, ch2), (left, right)))

    tree = heap[0][2]
    codes = {}

    def makeCode(node, code):

        if isinstance(node, str):
            codes[node] = code or "0"
        else:
            makeCode(node[0], code+"0")
            makeCode(node[1], code+"1")

    makeCode(tree, "")

    return codes


# 테스트 코드
text = "aaabaacdd"
codes = huffman(text)

encoded = ''.join(codes[ch] for ch in text)

print("Huffman Code:", codes)
print("압축 결과:", encoded)
print("압축 전:", len(text)*8, "bits")
print("압축 후:", len(encoded), "bits")

# 압축 해제
decoded = ""
code = ""

for bit in encoded:
    code += bit

    for ch in codes:
        if codes[ch] == code:
            decoded += ch
            code = ""
            break

print("압축 해제:", decoded)