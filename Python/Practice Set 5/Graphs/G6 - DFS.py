class Solution:
    @staticmethod
    def dfs(graph):
        visited = {i: False for i in graph}
        result = []
        for node in graph:
            if not visited[node]:
                Solution._dfs(node, graph, visited, result)
        print(result)

    @staticmethod
    def _dfs(node, graph, visited, result):
        visited[node] = True
        result.append(node)
        for adj_node in graph[node]:
            if not visited[adj_node]:
                Solution._dfs(adj_node, graph, visited, result)


graph1 = {
    1: [2, 3],
    2: [1, 5, 6],
    3: [1, 4, 7],
    4: [3, 8],
    5: [2],
    6: [2],
    7: [3, 8],
    8: [4, 7]
}
Solution.dfs(graph1)

graph2 = {
    0: [1, 2, 3],
    1: [0],
    2: [0, 4],
    3: [0],
    4: [2]
}
Solution.dfs(graph2)

graph3 = {
    0: [1, 2],
    1: [0, 2],
    2: [1, 0, 3, 4],
    3: [2],
    4: [2]
}
Solution.dfs(graph3)

graph4 = {
    0: [1],
    1: [0, 2],
    2: [1],
    3: [4],
    4: [3]
}
Solution.dfs(graph4)
