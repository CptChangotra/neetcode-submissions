# if at the end of loop, i == len(nums) - 1, return true
# while loop with i = 0, as we need i after the execution of the loop
# for every nums[i], i increases by nums[i]

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        maxReach = 0
        i = 0
        while i < len(nums):
            # we overshot
            if maxReach < i:
                return False
            # get our new limits
            maxReach = max(maxReach, i + nums[i])
            # go till the new limits
            i += 1
            # if we got full freedom already, just leave
            if maxReach >= len(nums) - 1:
                return True
        return False