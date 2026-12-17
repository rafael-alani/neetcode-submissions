from math import comb
class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        # O(n!)

        # target -> 0..n
        #  == 0 => 0; == 1 => 1 if n in set(nums) O(n) -> bineary search O(log(n)) but still sorting n log n
        # target: 2 -> if 2 in set(nums) +1; for smaller nums if target - sn in set(nums)
        # c of dp [sn] + dp[target - sn] taken dp[sn]
        
        # O(n^2) O(n) -> time, space
        nums.sort()
        s = set(nums)
        
        dp = [0] * (target + 1)
        dp[0] = 1
        for t in range(target + 1):
            for n in nums:
                if n > t: break

                dp[t] += dp[t - n]
            # sum = 0
            # for n in nums:
            #     if not n <= (t // 2): break

            #     if t - n in s: 
            #         sum += comb(dp[n] + dp[t - n], dp[n])
            #         print(n, t)
            #         print(dp[n], dp[t - n])
            #         print(sum)

            # print(dp)
            # dp[t] += sum
            # dp[t] += 1 if t in nums else 0

        return dp[target]