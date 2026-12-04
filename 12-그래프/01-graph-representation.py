# 12장 9~13쪽 - Graph 구현

V = ['A', 'B', 'C', 'D', 'E']

E = [('A', 'B'), ('A', 'D'), ('A', 'E'),
     ('B', 'C'), ('B', 'E'), ('C', 'D')]

n = len(V)

# Adjacency Matrix
matrix = [[0]*n for i in range(n)]

for u, v in E:
    i = V.index(u)
    j = V.index(v)

    matrix[i][j] = 1
    matrix[j][i] = 1

print("Adjacency Matrix")

for row in matrix:
    print(row)


adjList = {v: [] for v in V}

for u, v in E:
    adjList[u].append(v)
    adjList[v].append(u)

print("\nAdjacency List")

for v in V:
    print(v, ":", adjList[v])