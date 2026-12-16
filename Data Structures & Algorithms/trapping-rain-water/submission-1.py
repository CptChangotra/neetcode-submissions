class Solution:
    def trap(self, height: List[int]) -> int:
        # use two pointer to iterate over the array
        # get the pointers at the higher towers
        # volume = min(higher towers) ** 2 - sum(lower towers)

        maxLefts = [0] * len(height)
        maxRights = [0] * len(height)
        maxLeft = height[0]
        maxRight = height[len(height) - 1]

        for i in range(len(height)):
            maxLeft = max(maxLeft, height[i])
            maxLefts[i] = maxLeft

        for i in range(len(height) - 1, -1, -1):
            maxRight = max(maxRight, height[i])
            maxRights[i] = maxRight

        res = 0
        for i in range(len(height)):
            res += min(maxLefts[i], maxRights[i]) - height[i]

        return res