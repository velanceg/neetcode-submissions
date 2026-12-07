from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m = len(grid)
        n = len(grid[0])

        directions = [(0,-1),(0,1),(-1,0),(1,0)]

        queue = deque()
        visited = set()
        for i in range(m):
            for j in range(n):
                if grid[i][j]==0:
                    queue.append((i,j,0))

        while queue:
            r,c,dist = queue.popleft()
            visited.add((r,c))
            for dr,dc in directions:
                nr, nc = r+dr, c+dc
                if nr not in range(0,m) or nc not in range(0,n) or grid[nr][nc]==-1 or (nr,nc) in visited:
                    continue
                grid[nr][nc] = min(grid[nr][nc], 1+dist)
                queue.append((nr,nc,grid[nr][nc]))
