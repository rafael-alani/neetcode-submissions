from functools import cache

class Solution:
    def integerBreak(self, n: int) -> int:
        # c^m 10*2
        
        # O(n) O(n)
        # @cache
        # def dfs(budget):
        #     # if budget < 0: return 0
        #     # if not budget: return
        #     if budget == 0: return 1

        #     prod = 0 
        #     limit = budget if budget == n else budget +1
        #     for i in range(1, limit):
        #         prod = max(prod, dfs(budget - i) * i)
            
        #     return prod
        
        # return dfs(n)

        
        dp = [1] * (n + 1)

        for i in range(1, n+1):
            limit = i if i == n else i + 1

            prod = 0
            for j in range(1, limit):
                prod = max(prod, dp[i - j] * j)
            
            dp[i] = prod
        
        return dp[n]
