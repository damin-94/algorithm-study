# 12장 79~97쪽 - Dijkstra Algorithm

def Dijkstra(G, r):

    V = set(G.keys())
    S = set()

    d = {u: float('inf') for u in V}
    prev = {u: None for u in V}

    d[r] = 0

    while S != V:

        u = min(V-S, key=lambda u: d[u])
        S.add(u)

        for v, weight in G[u]:

            if v not in S and d[u]+weight < d[v]:
                d[v] = d[u] + weight
                prev[v] = u

    return S, d, prev


G = {
    'A': [('E', 247)],
    'B': [('A', 35), ('C', 126), ('F', 150)],
    'C': [('D', 117), ('F', 162), ('G', 220)],
    'D': [],
    'E': [('H', 98)],
    'F': [('E', 82), ('G', 154), ('H', 120)],
    'G': [('I', 106)],
    'H': [],
    'I': []
}

S, d, prev = Dijkstra(G, 'B')

print("Vertex\tDistance\tPrevious")

for v in G:
    print(v, "\t", d[v], "\t\t", prev[v])