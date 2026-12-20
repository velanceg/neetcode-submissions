class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        is_buy = True
        profit = 0
        buy_price = None
        sell_price = None

        for i in range(len(prices)-1):
            if is_buy and prices[i]<prices[i+1]:
                buy_price = prices[i]
                is_buy = False
            elif not is_buy and prices[i]>prices[i+1]:
                sell_price = prices[i]
                profit += (sell_price - buy_price)
                is_buy = True
                sell_price, buy_price = None, None
        
        if not is_buy and buy_price < prices[len(prices)-1]:
            sell_price = prices[len(prices)-1]
            profit += (sell_price - buy_price)
        
        return profit
