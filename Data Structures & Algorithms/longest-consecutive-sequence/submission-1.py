class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
            
        nums.sort()
        count, maxCount = 0, 0

        for idx in range(len(nums) - 1):
            diff = nums[idx + 1] - nums[idx]
            if diff == 1:
                count += 1
                maxCount = max(maxCount, count)
            elif diff == 0:
                continue
            else:
                count = 0
        
        return maxCount + 1