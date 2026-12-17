class Solution:

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # this also just union find, didn't realise
        class Node:
            def __init__(self, val):
                self.val = val
                self.adj = set()
            
        mapping = {}
        def construct(pre):
            for p in pre:
                n1, deps1 = mapping.setdefault(p[0], (Node(p[0]), 0))
                n2, deps2 = mapping.setdefault(p[1], (Node(p[1]), 0))
                mapping[p[1]] = (n2, deps2 + 1)

                n1.adj.add(n2)

        visited = set()
        visiting = set()
        def dfs_loop(n: Node):
            if n in visiting:
                return True
            
            if n in visited:
                return False

            visiting.add(n)
            for nn in n.adj:
                if dfs_loop(nn):
                    return True
            
            visiting.remove(n)
            visited.add(n)
            return False

        construct(prerequisites)
        heads = [n for (n, c) in mapping.values()]
        for head in heads:
            if dfs_loop(head):
                return False
        return True
        # graph = self.construct(prerequisites)
        # visited = set()
        # return self.contains_cycle(graph)