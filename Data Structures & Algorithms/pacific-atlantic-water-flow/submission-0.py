from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pac = [[False] * cols for _ in range(rows)]
        alt = [[False] * cols for _ in range(rows)]
        directions = [(0,-1),(0,1),(-1,0),(1,0)]

        def bfs(source, ocean):
            print(source)
            queue = deque(source)
            while queue:
                r,c = queue.popleft()
                ocean[r][c] = True
                for dr,dc in directions:
                    nr,nc = r+dr,c+dc
                    if nr in range(rows) and nc in range(cols) and not ocean[nr][nc] and heights[nr][nc]>=heights[r][c]:
                        queue.append((nr,nc))
        
        pacific = []
        atlantic = []

        for i in range(rows):
            pacific.append((i,0))
            atlantic.append((i,cols-1))
        
        for i in range(cols):
            pacific.append((0,i))
            atlantic.append((rows-1,i))
        

        
        bfs(pacific,pac)
        bfs(atlantic,alt)

        print(pac)
        print(alt)

        res = []
        for r in range(rows):
            for c in range(cols):
                if pac[r][c] and alt[r][c]:
                    res.append([r,c])
        
        return res


