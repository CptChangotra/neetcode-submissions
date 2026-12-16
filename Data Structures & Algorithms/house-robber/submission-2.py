
class Solution:
    def rob(self, nums: List[int]) -> int:
        l = len(nums)
        if l == 1: return nums[0]

        # 2 in the end for buffer
        dp = [0] * (l + 1)

        dp[l - 1] = nums[l - 1]

        for i in range(l - 2, -1, -1):
            dp[i] = max(nums[i] + dp[i + 2], dp[i + 1])

        return dp[0]