class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1

        while l < r:
            lv = numbers[l]
            rv = numbers[r]

            while lv + rv > target:
                r -= 1
                rv = numbers[r]

            if lv + rv == target:
                return [l + 1, r + 1]
            
            l += 1