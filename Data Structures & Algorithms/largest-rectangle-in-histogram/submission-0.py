class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        
        maxRect = 0
        for i, h in enumerate(heights):
            stackW = 0
            while stack and h < stack[-1][0]:
                stackH, w = stack.pop()
                stackW += w

                maxRect = max(maxRect, stackH * stackW)
            stack.append([h, stackW])

            if stack and h == stack[-1][0]:
                stack[-1][1] += 1
            else:
                stack.append([h, 1])
            
        stackW = 0
        while stack:
            h, w = stack.pop()
            stackW += w

            maxRect = max(maxRect, h * stackW)

        return maxRect