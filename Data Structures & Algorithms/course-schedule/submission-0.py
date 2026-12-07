class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        def is_cycle(rec_stack, visited, node):
            if rec_stack[node]:
                return True
            
            if visited[node]:
                return False
            
            visited[node] = True
            rec_stack[node] = True

            for adjacent in graph[node]:
                if is_cycle(rec_stack, visited, adjacent):
                    return True
            
            rec_stack[node] = False
            return False
        
        graph = {node:[] for node in range(numCourses)}
        for u,v in prerequisites:
            graph[v].append(u)

        print(graph)
        
        visited = [False] * len(graph)
        rec_stack = [False] * len(graph)

        for i in range(numCourses):
            if is_cycle(rec_stack, visited, i):
                return False
        
        return True

