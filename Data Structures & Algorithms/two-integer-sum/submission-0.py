class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a dictionary. key = the number. value = its index
        buckets = {}
        res = []
        # what to add in i (cand) so that it equals the target?
        # nums[i] + ? = target
        # target - nums[i] = ?
        for i in range(len(nums)):
            candidate = target - nums[i]
            if candidate in buckets:
                res.append(buckets[candidate])
                res.append(i)
            # cand to be found later on
            buckets[nums[i]] = i
        return res

        