class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2
            num = nums[mid]

            if num == target:
                return mid

            # one half of the array is always sorted
            if nums[left] <= num:
                if nums[left] <= target < num:
                    right = mid - 1
                else:
                    left = mid + 1
            else :
                if num < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1