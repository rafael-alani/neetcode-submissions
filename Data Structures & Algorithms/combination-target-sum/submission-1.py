class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []

        # def backtrack(idx, currNums):
        #     nonlocal target
        #     if sum(currNums) == target:
        #         res.append(currNums.copy())
        #         return
        #     if sum(currNums) > target or idx >= len(nums):
        #         return
            
        #     currNums.append(nums[idx])
        #     backtrack(idx, currNums)
        #     currNums.pop()
        #     backtrack(idx + 1, currNums)
            
        def backtrack(currNums = []):
            nonlocal target
            if sum(currNums) == target:
                res.append(currNums)
            if sum(currNums) > target:
                return
            
            for num in nums:
                if currNums and num > currNums[-1]:
                    break
                temp = backtrack([*currNums, num])


        # backtrack(0, [])
        backtrack()
        return res