class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        class Node:
            def __init__(self, val):
                self.val = val
                visited = False
                self.adj = []
        
        mapping = {id: [] for id in range(n)}
        for edge in edges:
            mapping[edge[0]].append(edge[1])
            mapping[edge[1]].append(edge[0])

        visiting = set()
        def dfs_loop(node, parent):
            if node in visiting:
                return True
            
            visiting.add(node)
            for adj in mapping[node]:
                if adj == parent:
                    continue

                if dfs_loop(adj, node):
                    return True

            return False

        if dfs_loop(0, -1):
            return False
        return len(visiting) == n
        # for node, adj in mapping.items():
        #     if dfs_loop(node, node):
        #         return False
        # return True

        
