class Solution:
    def trap(self, height: List[int]) -> int:
        # use two pointer to iterate over the array
        # get the pointers at the higher towers
        # volume = min(higher towers) ** 2 - sum(lower towers)

        i = 0
        j = len(height) - 1

        leftMax = height[i]
        rightMax = height[j]

        res = 0

        while i < j:
            if height[i] < height[j]:
                i += 1
                leftMax = max(leftMax, height[i])
                res += leftMax - height[i]
            else:
                j -= 1
                rightMax = max(rightMax, height[j])
                res += rightMax - height[j]

        return res