import math

class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        zeroSum = 0

        # State: idx: 0, isAliceTurn: True -> 
        # if isAliceTurn:
        # max over rec(1, False, zeroSum) rec(2, False, zeroSum) rec(3, False, zeroSum)
        # else
        # min over rec(1, False, zeroSum) rec(2, False, zeroSum) rec(3, False, zeroSum)

        # O(3^n * s) O(n * s) if dfs method, where s is the maximum obtainable number by adding the stoneValues

        # We can optimse this by building from the start of the array 
        # only keep the max and min for each idx => O(n) O(n)

        dp = [[0] * (len(stoneValue) + 1) for _ in range(2)]
        
        # for i in range(1, len(stoneValue) + 1):
        #     currMax, currMin = -math.inf, math.inf
        #     for offset in range(max(i - 3, 0), i):
        #         currMax = max(currMax, dp[0][offset] + stoneValue[offset])
        #      for offset in range(max(i - 3, 1), i):
        #         currMin = min(currMin, dp[1][offset] - stoneValue[offset])
        #     dp[1][i] = currMax
        #     dp[0][i] = currMin

        # end = len(stoneValue) + 1
        # for i in range(end):
        #     for offset in range(i, min(i + 3, end)):
        #         dp[1][offset] = max(dp[1][offset], dp[0][i] + sum(stoneValue[i : offset + 1]))
            
        #     if i + 1 == end: break
        #     for offset in range(i + 1, min(i + 4, end)):
        #         dp[0][offset] = min(dp[0][offset], dp[1][i + 1] - sum(stoneValue[i + 1 : offset + 1]))
        
        # zeroSum = 0
        # if abs(dp[0][end - 1]) < abs(dp[1][end - 1]):
        #     zeroSum = dp[0][end - 1]
        # else:
        #     zeroSum = dp[1][end - 1]
        # print(dp)

        n = len(stoneValue)
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            dp[i] = -math.inf
            
            sumStones = 0
            for j in range(i, min(i + 3, n)):
                sumStones += stoneValue[j]
                dp[i] = max(dp[i], sumStones - dp[j + 1])
            

        if dp[0] > 0:
            return "Alice"
        elif dp[0] < 0:
            return "Bob"
        else:
            return "Tie"