class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        # maxHeightLeft = [0] * (len(height))
        # for idx in range(1, len(height)):
        #     maxHeightLeft[idx] = max(maxHeightLeft[idx - 1], height[idx])
        
        # maxHeightRight = [0] * (len(height) + 1)
        # for idx in range(len(height) -1, -1, -1):
        #     maxHeightRight[idx] = max(maxHeightRight[idx + 1], height[idx])
        
        # res = []
        # for ml, mr, h in zip(maxHeightLeft, maxHeightRight, height):
        #     res.append(max(min(ml, mr) - h, 0))
        
        # return sum(res)

        l, r = 0, len(height) - 1
        maxLeft, maxRight = height[l], height[r]
        water = 0
        while l < r:
            if maxLeft < maxRight:
                l += 1
                maxLeft = max(maxLeft, height[l])
                water += maxLeft - height[l]
                
            else:
                r -= 1
                maxRight = max(maxRight, height[r])
                water += maxRight - height[r]
        
        return water

        # nextPeaks = [(0, 0)] * len(height)

        # for i in range(len(height) - 2, 0, -1):
        #     if height[i - 1] <= height[i] >= height[i + 1]:
        #         nextPeaks[i - 1] = (i, height[i])
        #     else:
        #         nextPeaks[i - 1] = nextPeaks[i]
            
        # l, r= 0, 0
        # waterVolume, currWaterVolume = 0, 0
        # while r != len(height):
        #     if nextPeaks[r][0] == r:
        #         waterVolume += currWaterVolume
        #         currWaterVolume = 0
        #         l = r

        #     currWaterVolume += max(min(height[l], nextPeaks[r][1]) - height[r], 0)

        #     r += 1

        # return waterVolume    