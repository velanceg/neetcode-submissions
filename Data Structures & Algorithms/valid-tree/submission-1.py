from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        def is_cycle(node, parent):
            visited[node] = True

            for adjacent in graph[node]:
                if not visited[adjacent]:
                    if is_cycle(adjacent, node):
                        return True
                elif parent!=adjacent:
                    return True
            
            return False
        
        
        graph = defaultdict(list)

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        visited = [False] * n
        
        if is_cycle(0, -1) or not all(visited):
            return False
        
        return True
        

