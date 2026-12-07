class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort()
        graph = {src:[] for src,dst in tickets}

        for src,dst in tickets:
            graph[src].append(dst)
        
        res = ["JFK"]

        def dfs(src):
            if len(res)==len(tickets)+1:
                return True
            
            if src not in graph:
                return False
            
            tmp = graph[src]
            for i, adjacent in enumerate(tmp):
                res.append(adjacent)
                graph[src].pop(i)

                if dfs(adjacent):
                    return True
                
                res.pop()
                graph[src].insert(i, adjacent)
            
            return False
        
        dfs("JFK")
        return res