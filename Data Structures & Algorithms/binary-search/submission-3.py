class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = l + ((r - l) // 2)

            if nums[m] == target:
                return m
            elif nums[m] > target:
                r = m - 1
            else:
                l = m + 1
        
        return -1
        # idx = len(nums) // 2
        # jumpSize = len(nums) // 4

        # while jumpSize:
        #     if target < nums[idx]:
        #         idx -= jumpSize
        #     elif target > nums[idx]:
        #         idx += jumpSize
        #     else:
        #         return idx
            
        #     jumpSize //= 2
    
        # return -1
                