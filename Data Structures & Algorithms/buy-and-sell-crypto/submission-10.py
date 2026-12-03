class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProf = 0
        lt = 0
        rt = 0
        while rt < len(prices):
            if prices[lt] > prices[rt]:
                lt = rt
            maxProf = max(maxProf, prices[rt] - prices[lt])
            rt += 1
        return maxProf