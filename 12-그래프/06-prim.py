# 12장 54~60쪽 - Prim's Algorithm

def Prim(G, r):

    V = set(G.keys())
    MST = set()

    d = {u: float('inf') for u in V}
    tree = {u: None for u in V}

    d[r] = 0

    while MST != V:

        u = min(V-MST, key=lambda u: d[u])
        MST.add(u)

        for v, weight in G[u]:

            if v in V-MST and weight < d[v]:
                d[v] = weight
                tree[v] = u

    return MST, d, tree


# PPT 56쪽 그래프 예제
G = {
    'A': [('B', 100), ('C', 89), ('D', 77)],
    'B': [('A', 100), ('D', 55), ('E', 111)],
    'C': [('A', 89), ('D', 32)],
    'D': [('A', 77), ('B', 55), ('C', 32), ('E', 99)],
    'E': [('B', 111), ('D', 99)]
}

MST, d, tree = Prim(G, 'A')

for v in G:
    if tree[v] is not None:
        print(tree[v], "-", v, ":", d[v])

print("총 비용:", sum(d.values()))