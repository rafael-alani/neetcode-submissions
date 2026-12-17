class Solution:
    def robSub(self, nums):
        rob1, rob2 = 0, 0

        for idx, num in enumerate(nums):
            # if idx == 0 or idx == 1: continue

            temp = max(rob2, rob1 + num)
            rob1 = rob2
            rob2 = temp

        return rob2

    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 3: return max(nums)

        return max(self.robSub(nums[1:]), self.robSub(nums[:-1]))