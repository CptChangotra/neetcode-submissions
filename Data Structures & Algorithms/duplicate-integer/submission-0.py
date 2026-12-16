class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        buckets = {}
        for i in range(len(nums)):
            if nums[i] in buckets:
                return True
            buckets[nums[i]] = nums[i]
        return False