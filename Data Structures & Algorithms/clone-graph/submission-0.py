"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        visited = set()
        queue = deque([node])

        clone = Node()
        mapping = {}
        mapping[node] = clone

        while(queue):
            n = queue.pop()
            n_copy = mapping[n]
            n_copy.val = n.val
            visited.add(n)
            if not n.neighbors:
                continue
            
            copy = []
            for neighbor in n.neighbors:
                if neighbor not in visited: 
                    queue.append(neighbor)
                temp = mapping.setdefault(neighbor, Node())
                copy.append(temp)

            n_copy.neighbors = copy
        
        return clone

        