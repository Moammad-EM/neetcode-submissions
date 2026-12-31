class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy = math.inf

        for price in prices:
            if price < buy:
                buy = price

            new_profit = price - buy
            if new_profit > profit:
                profit = new_profit


        return profit