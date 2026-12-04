# 12장 25~53쪽 - Kruskal's Algorithm

class DisjointSet:

    def __init__(self, size):
        self.parent = [i for i in range(size)]
        self.rank = [0] * size

    def find(self, x):
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX == rootY:
            return

        if self.rank[rootX] < self.rank[rootY]:
            self.parent[rootX] = rootY
        else:
            self.parent[rootY] = rootX
            if self.rank[rootX] == self.rank[rootY]:
                self.rank[rootX] += 1


def MST_Kruskal(G, w):

    V, E = G
    MST = []
    ds = DisjointSet(len(V))
    index = {v: i for i, v in enumerate(V)}

    SortedE = sorted(E, key=lambda e: w[e])

    for u, v in SortedE:

        if ds.find(index[u]) != ds.find(index[v]):
            MST.append((u, v))
            ds.union(index[u], index[v])

    return MST


V = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']

w = {
    ('A', 'B'): 35,
    ('E', 'F'): 82,
    ('E', 'H'): 98,
    ('G', 'I'): 106,
    ('C', 'D'): 117,
    ('F', 'H'): 120,
    ('B', 'C'): 126,
    ('B', 'F'): 150,
    ('F', 'G'): 154,
    ('C', 'F'): 162,
    ('C', 'G'): 220,
    ('A', 'E'): 247
}

E = list(w)
G = (V, E)

MST = MST_Kruskal(G, w)

for u, v in MST:
    print(u, "-", v, ":", w[(u, v)])

print("총 비용:", sum(w[e] for e in MST))