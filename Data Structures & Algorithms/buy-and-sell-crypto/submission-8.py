class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        lt = 0
        rt = 0
        while rt < len(prices):
            if prices[rt] < prices[lt]:
                lt = rt
            maxP = max(maxP, prices[rt] - prices[lt])
            rt += 1
        return maxP