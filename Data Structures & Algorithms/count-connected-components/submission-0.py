class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        def dfs(node):
            visited[node] = True
            for adjacent in graph[node]:
                if not visited[adjacent]:
                    dfs(adjacent)
        
        graph = defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        visited = [False] * n
        count = 0
        for i in range(n):
            if not visited[i]:
                count+=1
                dfs(i)
        
        return count