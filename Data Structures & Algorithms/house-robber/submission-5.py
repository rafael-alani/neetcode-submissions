class Solution:
    def rob(self, nums: List[int]) -> int:
    
        # 9 8 1 1 8
        # 9 8 x
        # 0 9 y

        # x = prev excluding + num cur
        # y = max(Prev_e, prev_i)

        
        inc = nums[0]
        ex = 0

        for i in range(1, len(nums)):
            x = ex + nums[i]
            y = max(ex, inc)

            inc, ex = x, y

        return max(inc, ex)
