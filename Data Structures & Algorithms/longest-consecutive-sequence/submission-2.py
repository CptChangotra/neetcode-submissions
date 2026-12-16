class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        myDict = {}
        numSet = set(nums)
        currNum = 0
        currStreak = 0
        longest = 0
        for i in range(len(nums)):
            myDict[nums[i]] = nums[i]
        for i in range(len(nums)):
            if not(nums[i] - 1) in myDict:
                currNum = nums[i]
                currStreak = 0
                while currNum in numSet:
                    currNum += 1
                    currStreak += 1
                longest = max(longest, currStreak)
        return longest
