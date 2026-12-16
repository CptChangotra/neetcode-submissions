class Solution:
    def climbStairs(self, n: int) -> int:
        # Bottom Up
        if n <= 3:
            return n
        
        dp = [-1] * (n + 1)
        dp[1] = 1
        dp[2] = 2
        dp[3] = 3

        for i in range(4, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[n]