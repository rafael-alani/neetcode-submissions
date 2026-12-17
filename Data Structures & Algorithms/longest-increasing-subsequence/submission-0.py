from functools import cache

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        @cache
        def dfs (i, j):
            if i >= len(nums): return 0

            if nums[i] > j:
                return max(dfs(i + 1, nums[i]) + 1, dfs(i + 1, j)) 
            else:
                return dfs(i + 1, j)
    
        return dfs(0, -1001)