class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # 
        # our current decision is based on looking only at the 2 previous possible decisions
        # we don't need to keep track of all history of decisions 
        # last 2 give perfect information

        #  curr = min(prev1 + cost1, prev2 + cost2)
        # prev1, prev2 = prev2, curr
        # return curr


        prev1 = 0# init pos 0
        prev2 = 0# init pos 1
        curr = 0
        for i in range(2, len(cost) + 1):

            print(prev1, prev2)
            
            curr = curr = min(prev2 + cost[i - 2], prev1 + cost[i - 1])
            prev2, prev1 = prev1, curr
            
            print(prev1, prev2)
        return curr