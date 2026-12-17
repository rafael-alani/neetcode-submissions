from functools import cache

class Solution:
    def integerBreak(self, n: int) -> int:
        # c^m 10*2
        
        # O(n) O(n)
        @cache
        def dfs(budget):
            # if budget < 0: return 0
            # if not budget: return
            if budget == 0: return 1

            prod = 0 if budget == n else budget -1
            for i in range(1, budget + 1):
                prod = max(prod, dfs(budget - i) * i)
            
            return prod
        
        return max(i * dfs(n - i) for i in range(1, n))