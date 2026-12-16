# problem divided to sub problem -> find local min
# suffixes: i + 1 and i + 2, compare then who has the min value
# once you compare the least value, maximise the steps so that it reached size + 1

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        l = len(cost)
        dp = [0] * (l)

        dp[0] = cost[0]
        dp[1] = cost[1]

        for i in range(2, l):
            dp[i] = cost[i] + min(dp[i - 1], dp[i - 2])

        return min(dp[l - 1], dp[l - 2])