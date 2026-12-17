class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []

        def backtrack(currNums):
            nonlocal target
            if sum(currNums) == target:
                res.append(currNums)
            if sum(currNums) > target:
                return
            
            for num in nums:
                if currNums and num > currNums[-1]:
                    break
                temp = backtrack([*currNums, num])


        backtrack([])
        return res