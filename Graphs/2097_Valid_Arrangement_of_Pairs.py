
class Solution:
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Build directed graph
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # Find starting node
        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        result = []

        # DFS
        def dfs(node):
            while graph[node]:
                next_node = graph[node].pop()
                dfs(next_node)

            result.append(node)

        dfs(start)

        result.reverse()

        # Convert nodes into pairs
        ans = []

        for i in range(len(result) - 1):
            ans.append([result[i], result[i + 1]])

        return ans
