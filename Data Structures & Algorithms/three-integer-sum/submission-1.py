class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort nums
        # three pointers = one pointer i + two pointers j k
        # iterate over the array, i at zero index j at middle 

        # first lock i, then make j and k --
        # --iterate over the array to look for sum

        # [-4 | -1, -1, 0, 1, 2]
        #   i   j             k

        # [-4 | -1 | -1, 0, 1, 2]
        #   j    i             k

        # if j == i : j++
        # if k == i : k--
        # inner loop ender: j > k
        # outer ultimate loop ender: i = len(nums)

        nums = sorted(nums)
        res = []

        for i in range(len(nums)):
            j = i + 1
            k = len(nums) - 1

            if i == j:
                j += 1
                continue
            if i == k:
                k -= 1
                continue
            
            while j < k:
                sum = nums[i] + nums[j] + nums[k]

                if sum == 0:
                    triplet = tuple(sorted([nums[i], nums[j], nums[k]]))
                    res.append(triplet)
                    j += 1
                    k -= 1
                    continue
                
                if sum < 0:
                    j += 1
                    continue

                if sum > 0:
                    k -= 1
                    continue
        
        res = list(set(res))
        return res