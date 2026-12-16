# Problem link - https://www.geeksforgeeks.org/problems/number-of-provinces/1
# Solution - https://www.youtube.com/watch?v=ACzkVtewUYA&list=PLgUwDviBIf0oE3gA41TKO2H5bHpPd7fzn&index=7\


class Solution:
    @staticmethod
    def find_num_provinces(mtx):
        graph = Solution._get_graph(mtx)
        result = 0
        visited = {i: False for i in graph}
        for node in graph:
            if not visited[node]:
                result += 1
                Solution._dfs(graph, node, visited)
        return result

    @staticmethod
    def _dfs(graph, node, visited):
        visited[node] = True
        for adj_node in graph[node]:
            if not visited[adj_node]:
                Solution._dfs(graph, adj_node, visited)

    @staticmethod
    def _get_graph(mtx):
        n = len(mtx)
        graph = {i: [] for i in range(n)}
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                elif mtx[i][j] == 1:
                    graph[i].append(j)
                    graph[j].append(i)
        return graph


print(
    Solution.find_num_provinces(
        [
            [1, 0, 1],
            [0, 1, 0],
            [1, 0, 1]
        ]
    )
)

print(
    Solution.find_num_provinces(
        [
            [1, 1],
            [1, 1]
        ]
    )
)

print(Solution.find_num_provinces([[1, 0, 0], [0, 1, 0], [0, 0, 1]]))