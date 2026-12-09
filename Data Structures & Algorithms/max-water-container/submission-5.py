class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights)-1
        size = 0
        while l < r:
            width = min(heights[l],heights[r]) * (r-l)
            size = max(width,size)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return size