class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        lt = 0
        rt = len(heights) - 1
        while lt < rt:
            width = rt - lt
            height = min(heights[rt], heights[lt])
            maxArea = max(maxArea, width * height)
            if heights[lt] <= heights[rt]:
                lt += 1
            else:
                rt -= 1
        return maxArea