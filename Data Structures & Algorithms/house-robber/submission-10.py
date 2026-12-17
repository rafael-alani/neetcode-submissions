from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
    
        # 9 8 1 1 8
        # 9 8 x
        # 0 9 y

        # x = prev excluding + num cur
        # y = max(Prev_e, prev_i)

        
        # inc = nums[0]
        # ex = 0

        # for i in range(1, len(nums)):
        #     x = ex + nums[i]
        #     y = max(ex, inc)

        #     inc, ex = x, y

        # return max(inc, ex)

        # dp = [[0] * len(nums) for _ in range(2)]

        # dp[1][0] = nums[0]
        # for i in range(1, len(nums)):
        #     dp[1][i] = dp[0][i - 1] + nums[i]
        #     dp[0][i] = max(dp[1][i - 1], dp[0][i - 1])

        # return max(dp[0][len(nums) - 1], dp[1][len(nums) - 1])
        @cache
        def dfs(i):
            if i >= len(nums): return 0

            return max(dfs(i + 2) + nums[i], dfs(i + 1))

        return dfs(0)
