class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currSum = nums[0]
        maxSum = nums[0]

        for num in nums[1:]:
            # would you leave your current partner for a hotter one?
            currSum = max(num, currSum + num)
            # is she hotter?
            if currSum < num:
                currSum = num
            else:
                maxSum = max(currSum, maxSum)
        
        return maxSum