# 12장 15~19쪽 - Depth First Search

graph = {
    1: [2, 3],
    2: [4, 5],
    3: [4, 6],
    4: [5, 7],
    5: [7],
    6: [7],
    7: []
}

visited = [False] * 8


def DFS(v):

    visited[v] = True
    print(v, end=" ")

    for u in graph[v]:
        if not visited[u]:
            DFS(u)


DFS(1)