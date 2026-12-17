class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = [0] * (len(nums) + 1)

        cache[1] = nums[0]
        for idx, num in enumerate(nums):
            if idx == 0: continue

            cache[idx + 1] = max(cache[idx], cache[idx - 1] + num)

        return cache[-1]