class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currSum = nums[0]
        maxSum = nums[0]

        for num in nums[1:]:
            # would you leave your current partner for a hotter one?
            currSum = max(num, currSum + num)
            # is she hotter?
            if currSum < num:
                # well, i'm greedy, so why not
                currSum = num
            else:
                # she isn't hotter, my gf is still the hottest
                maxSum = max(currSum, maxSum)
        
        return maxSum