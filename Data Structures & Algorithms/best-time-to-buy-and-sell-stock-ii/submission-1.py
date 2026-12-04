class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProf = 0
        lt = 0
        rt = 0
        while rt < len(prices):
            if prices[rt] > prices[lt]:
                maxProf += prices[rt] - prices[lt]
            lt = rt
            rt += 1
        return maxProf