class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        sell = 0
        buy = prices[0]
        
        for p in range(len(prices) -1):
            if buy < prices[p+1] :
                sell = prices[p+1] - buy
                profit += sell
                buy = prices[p+1]
            else:
                buy = prices[p+1]
        return profit            