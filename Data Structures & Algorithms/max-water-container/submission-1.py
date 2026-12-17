class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        maxWater, currWater = 0, 0

        while left < right:
            currWater = (right - left) * min(heights[right], heights[left])
            maxWater = max(currWater, maxWater)

            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
            
        return maxWater