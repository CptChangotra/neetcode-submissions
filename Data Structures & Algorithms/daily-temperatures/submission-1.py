class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # intiatilize a stack for each elemtn in the array
        # if the stack has a new max, stop the stack --
        # and put len(stack) - 1 in res
        # reset the stack for the new array.

        # maybe reverse pop?

        res = [0] * len(temperatures)
        stack = []
        # stack = monotonic decreasing stack with [temp, idx]

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                loserTemp, loserIdx = stack.pop()
                res[loserIdx] = i - loserIdx
            stack.append((t,i))

        return res