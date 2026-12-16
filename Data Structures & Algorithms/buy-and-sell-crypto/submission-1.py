class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # buy at i profit
        # sell at some i + n profit
        # if no profit, do not sell, hence return 0

        # sliding window of variable length
        # window to decide the difference

        l = 0
        maxProfit = 0

        for r in range(len(prices)):
            if prices[r] < prices[l]: 
                l = r
            if prices[l] < prices[r]:
                maxProfit = max(maxProfit, prices[r] - prices[l])
        
        return maxProfit