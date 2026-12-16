class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # optimize the distance and height on the x and y axis
        # breadth = difference between indexes
        # height = min(h1, h2) ** 2
        # turn decides whether i moves or j

        # from there calcuate capacity for each, and then
        # keep track of the maximum capacity

        maxCapacity = 0
        i = 0
        j = len(heights) - 1

        while i <= j:
            height = min(heights[i], heights[j])
            breadth = j - i

            currCapacity = height * breadth
            maxCapacity = max(currCapacity, maxCapacity)

            if heights[i] < heights[j]:
                i += 1
                continue
            else:
                j -= 1
                continue
        
        return maxCapacity
