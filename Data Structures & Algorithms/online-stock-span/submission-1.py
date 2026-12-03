class StockSpanner:

    def __init__(self):
        self.prices = []
        self.minVal = float('inf')
        self.maxVal = -1
    def next(self, price: int) -> int:
        # count backwards from today
        self.prices.append(price)

        if price >= self.maxVal:
            self.maxVal = price
            return len(self.prices)
        if price < self.minVal:
            self.minVal = price
            return 1

        counter = 0
        rt = len(self.prices) - 1
        while rt > -1 and self.prices[rt] <= price:
            counter += 1
            rt -= 1
        return counter


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)