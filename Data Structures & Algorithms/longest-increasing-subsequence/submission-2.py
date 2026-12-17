from functools import cache

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # @cache
        # def dfs (i, j):
        #     if i >= len(nums): return 0

        #     if nums[i] > j:
        #         return max(dfs(i + 1, nums[i]) + 1, dfs(i + 1, j)) 
        #     else:
        #         return dfs(i + 1, j)
    
        # return dfs(0, -1001)
        # @cache
        # def dfs(i, prev):
        #     if i == len(nums): return 0

        #     skip = dfs(i + 1, prev)
            
        #     take = 0
        #     if prev == -1 or nums[i] > nums[prev]:
        #         take = 1 + dfs(i + 1, i)
            
        #     return max(take, skip)

        # return dfs(0, -1)
    
        
        dp = [[0] * (len(nums) + 1) for _ in range(len(nums) + 1)]
        for i in range(len(nums) -1, -1, -1):
            for prev in range(i -1, -2, -1):
                skip = dp[i + 1][prev]

                take = 0
                if prev == -1 or nums[i] > nums[prev]:
                    take = 1 + dp[i + 1][i]
                
                dp[i][prev] = max(take, skip)

        return dp[0][-1]
