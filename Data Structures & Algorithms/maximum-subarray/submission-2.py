import math
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = 0
        r = 0
        res = -math.inf
        while r < len(nums):
            if maxSum < 0:
                maxSum = 0
            maxSum += nums[r]
            res = max(res, maxSum)
            r += 1
            
        return res


            # while maxSum >= 0 and r < len(nums):
            #     maxSum += nums[r]
            #     res = max(res, maxSum)
            #     r += 1
            
            # # advance l to next positive segment of the list
            # while l < len(nums):
            #     if nums [l - 1] < 0 and nums[l] > 0:
            #         break
                
            #     maxSum -= nums[l]
            #     l += 1