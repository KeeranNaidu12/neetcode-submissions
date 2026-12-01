class Solution:
    def maxArea(self, height: List[int]) -> int:
        start = 0
        end = len(height)-1
        maxArea = 0

        while start < end:
            width = end - start
            if height[end] < height[start]:
                maxArea = max(height[end] * width,maxArea)
                end -= 1
                
            else:
                maxArea = max(height[start] * width,maxArea)
                start +=1
        
        return maxArea
            