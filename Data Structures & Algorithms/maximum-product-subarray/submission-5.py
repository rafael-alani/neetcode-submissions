import math
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        zeros = []
        maxRes = -math.inf

        for idx, num in enumerate(nums):
            if num == 0:
                zeros.append(idx)
        zeros = [-1, *zeros, len(nums)]

        for id_z in range(len(zeros) - 1):
            s = zeros[id_z] + 1
            e = zeros[id_z + 1] - 1
            if s > e: continue
            if s == e:
                maxRes = max(maxRes, nums[s])
                continue

            countNegatives, prod = 0, 1
            firstNeg, lastNeg = -1, -1
            for id_num in range(s, e + 1):

                if nums[id_num] < 0:
                    countNegatives += 1
                    if countNegatives == 1:
                        firstNeg = id_num
                    lastNeg = id_num
            
                prod *= nums[id_num]

            if countNegatives % 2:
                prefix, suffix = 1, 1

                for id_num in range(s, firstNeg + 1):
                    prefix *= nums[id_num]
                for id_num in range(lastNeg, e + 1):
                    suffix *= nums[id_num]
                currMax = max(prod // prefix, prod // suffix)
                maxRes = max(maxRes, currMax)
            else:
                maxRes = max(maxRes, prod)
        
        return max(0, maxRes) if len(zeros) > 2 else maxRes