class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        toLeft = 1
        toRight = 1
        for i in range(len(nums)):
            res[i] = toLeft
            toLeft *= nums[i]
        for i in range(len(nums) - 1, -1, -1):
            # we have the toLeft already, 
            # just do toLeft * toRight = res
            res[i] *= toRight
            toRight *= nums[i]
        return res