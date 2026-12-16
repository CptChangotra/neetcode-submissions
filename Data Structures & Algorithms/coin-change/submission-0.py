# subproblem: from 1 coin recurse to sum of all coins
# update the amount still needed to add by 

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for currCoin in coins:
            for i in range(currCoin, amount + 1):
                dp[i] = min(dp[i - currCoin] + 1, dp[i])
        
        return dp[amount] if dp[amount] != float('inf') else -1