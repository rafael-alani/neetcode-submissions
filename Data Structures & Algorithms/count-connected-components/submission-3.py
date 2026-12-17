class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        class Union:
            def __init__(self, groups):
                self.groups = {id: id for id in range(groups)}
            
            def find(self, num):
                curr = num
                while self.groups[curr] != curr:
                    curr = self.groups[curr]
                
                self.groups[num] = curr
                return curr
            
            def union(self, num1, num2):
                self.groups[num2] = num1

                # for key, val in self.groups.items():
                #     if val == num2:
                #         self.find(key)

                return num1
            
        u = Union(n)

        for edge in edges:
            g1 = u.find(edge[0])
            g2 = u.find(edge[1])

            u.union(g1, g2)

        # return len(set(u.groups.values()))
        res = set()
        for id in range(n):
            res.add(u.find(id))
        
        return len(res)
