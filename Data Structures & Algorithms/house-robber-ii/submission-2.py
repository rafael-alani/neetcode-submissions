from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        # 7 10 2 8 -> 10
        # prev1, prev2
        # if idx == 0 or len(n - 1) 
        
        # O(2^n) -> O(n)
        if len(nums) == 1:
            return nums[0]
            
        @cache
        def dfs(i: int, j: int):
            if i >= j: return 0

            return max(nums[i] + dfs(i + 2, j), dfs(i + 1, j))

        return max(dfs(0, len(nums) - 1), dfs(1, len(nums)))