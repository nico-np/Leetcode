class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit: int = 0
        minimo: int = prices[0]
        for p in prices:
            minimo = min(minimo, p)
            max_profit = max(max_profit, p - minimo)
        return max_profit 