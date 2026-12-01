class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mP = 0
        lt = 0
        rt = 0
        while rt < len(prices):
            if prices[lt] < prices[rt]:
                mP = max(prices[rt] - prices[lt], mP)
            else:
                lt = rt
            rt += 1
        return mP