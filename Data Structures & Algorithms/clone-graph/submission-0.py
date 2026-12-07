"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        queue = deque()
        node_dict = {}
        visited = set()

        queue.append(node)

        while queue:
            old = queue.popleft()

            if old in visited:
                continue
            
            visited.add(old)

            new = Node(old.val) if old not in node_dict else node_dict[old]
            node_dict[old] = new

            for neighbor in old.neighbors:
                neighbor_new = Node(neighbor.val) if neighbor not in node_dict else node_dict[neighbor]
                node_dict[neighbor] = neighbor_new
                new.neighbors.append(neighbor_new)
                queue.append(neighbor)
        
        return node_dict[node]

        