class Solution:
    def hammingWeight(self, n: int) -> int:
        # count = 0
        # for i in range(33):
        #     if n & 2**i:
        #         count += 1
        
        # return count
        
        res = 0
        while n:
            res += 1 if n & 1 else 0
            n >>= 1
        
        return res