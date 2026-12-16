# if they overlap (prevEnd > currStart), merge them
# how to merge? take the prevEnd's start and currEnd,
# add to res [prevStart, currEnd]
# do not merge? as it as it is

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        res = [intervals[0]]

        for currStart, currEnd in intervals[1:]:
            prevEnd = res[-1][1]

            if currStart <= prevEnd:
                res[-1][1] = max(currEnd, prevEnd)
            else:
                res.append([currStart, currEnd])
        
        return res