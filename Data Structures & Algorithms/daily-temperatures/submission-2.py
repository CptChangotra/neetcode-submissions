class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # this is a game of monotonic decreasing stack.
        # the biggest one is the winner, and the winner kicks everyone out.
        # so to preserve the indexing ordering we take a --
        # --tuple of temperature with the older indexing (temp, idx)

        # and then onto our stack, we push the elements.
        # if the element we are pushing happens to be --
        # -- bigger than everyone else, we kick everyone smaller out (losers)--
        # --and record their high score in res[idx] = winnerIdx - idx --
        # --to show how long they stood their ground. 
        # we repeat this till the array is empty, 
        # and if the players still in the stack stand tall, it means
        # they were not eliminated, hence default value 0

        res = [0] * len(temperatures)
        stack = []
        # stack = monotonic decreasing stack with [temp, idx]

        for currIdx, currTemp in enumerate(temperatures):
            while stack and currTemp > stack[-1][0]:
                loserTemp, loserIdx = stack.pop()
                res[loserIdx] = currIdx - loserIdx
            stack.append((currTemp, currIdx))

        return res