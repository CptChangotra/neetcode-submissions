class Solution:
    def climbStairs(self, n: int) -> int:
        # Top Down
        if n <= 2:
            return n

        dp = [-1] * (n + 1)
        dp[1] = 1
        dp[2] = 2

        def helper(i):
            if dp[i] == -1:
                dp[i] = helper(i - 1) + helper(i - 2)
            return dp[i]

        helper(n)
        return dp[n]