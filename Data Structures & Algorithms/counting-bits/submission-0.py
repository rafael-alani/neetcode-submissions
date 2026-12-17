class Solution:
    def countBits(self, n: int) -> List[int]:
        # 127 -> 128 
        # 7 bits -> 1 bit

        # 1 + countBits(127 - 64) == 1 + countBits(319 - 256) bc both countBits(63)
        # keep track of highest power of 2 so far, build smallest -> largest

        dp = [0] * (n + 1)

        powTwo = 0
        for i in range(1, n + 1):
            if 2 ** (powTwo + 1) == i:
                powTwo += 1
            
            dp[i] = dp[i - 2 ** powTwo] + 1
        

        return dp

