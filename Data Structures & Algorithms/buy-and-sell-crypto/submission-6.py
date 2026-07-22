class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices) - 1
        res, buy, sell, i = 0, 0, 1, 1
        while i <= n:
            if prices[i] < prices[buy]:
                buy = i
            if prices[i] - prices[buy] > res:
                res = prices[i] - prices[buy]
            i += 1
        if res < 0: 
            return 0
        return res