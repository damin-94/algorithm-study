# 12장 30~34쪽 - Disjoint Set (Union-Find)

class DisjointSet:

    def __init__(self, size):
        self.parent = [i for i in range(size)]

    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x]
        return x

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX != rootY:
            self.parent[rootY] = rootX


ds = DisjointSet(10)
ds.union(1, 2)
print(ds.find(2))