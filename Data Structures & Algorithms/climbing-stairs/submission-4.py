from functools import cache
class Solution:
    @cache
    def climbStairs(self, n: int) -> int:
        # 0 -> n equiv n -> 0
        # stair n-2 1) stair n-1 or stair n
        # total ways n-2 sum(total_ways n-1, n)

        # if n <= 2: return n
        # return self.climbStairs(n - 2) + self.climbStairs(n - 1)

        # dp = [0] * (n + 1)
        # dp[1] = 1
        # dp[2] = 2

        # for i in range(3, n + 1):
        #     dp[i] = dp[i - 1] + dp[i - 2]

        # return dp[n]

        # dp = [0] * (n + 1)
        # dp[n - 1] = 1
        # dp[n - 2] = 2

        # for i in range (n - 3, -1, -1):
        #     dp[i] = dp[i + 1] + dp[i + 2]
        
        # return dp[0]

        dp = [0] * (3)
        dp[1] = 1
        dp[2] = 2

        for i in range(3, n + 1):
            temp = dp[1] + dp[2]
            dp[1], dp[2] = dp[2], temp

        return dp[2 if n >= 2 else 1]

