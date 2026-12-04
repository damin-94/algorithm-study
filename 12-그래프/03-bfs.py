# 12장 20~23쪽 - Breadth First Search

from collections import deque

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


def BFS(v):

    queue = deque()

    visited[v] = True
    queue.append(v)

    while queue:

        v = queue.popleft()
        print(v, end=" ")

        for u in graph[v]:
            if not visited[u]:
                visited[u] = True
                queue.append(u)


BFS(1)