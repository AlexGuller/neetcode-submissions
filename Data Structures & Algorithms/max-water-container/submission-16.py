class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        lt = 0
        rt = len(heights) - 1
        while lt <= rt:
            height = min(heights[lt], heights[rt])
            width = rt - lt
            maxArea = max(maxArea, height * width)
            if heights[lt] <= heights[rt]:
                lt += 1
            else:
                rt -= 1
        return maxArea