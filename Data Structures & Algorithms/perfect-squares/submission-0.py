from math import floor, sqrt
from functools import cache

class Solution:
    def numSquares(self, n: int) -> int:
        # 19 = 16 + 1 + 1 + 1 = 9 + 9 + 1
        # 19 = 13 + 6 = 4 + 9 + 4 + 1 + 1
        # Lower boundry - sum of squares of children
        
        # @cache
        # def dfs(reminder):
        #     if reminder == 0: return 0
            
        #     squares = reminder
        #     for i in range (1, reminder):
        #         if i * i > reminder:
        #             break

        #         squares = min(squares, 1 + dfs(reminder - i * i))
        #     return squares

        # return dfs(n)


        # O(n^2) O(n)
        dp = [0] * (n + 1)

        for i in range(1, n + 1):
            sq = i
            for j in range(1, i):
                if i - j ** 2 < 0:
                    break

                sq = min(sq, dp[i - j ** 2] + 1)
            
            dp[i] = sq
        
        return dp[n]