# overlapping = frmo x1 y1 x2 y2, y1 == x2
# O (nlogn) allowed so i can sort
# after sorting, use iter logic, the current x2 becomes the y1 and the
# forthcoming ones occupy the position of x2
# keep a counter to see how many times it was broken
# iterate for the length of intervals and then return the counter

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[1])
        prevEnd = intervals[0][1]
        count = 0
        
        # konsa pehle khtm horha h?
        # agr khtm hone se pehle hi start hogya, counter++
        for i in range(1, len(intervals)):
            currStart, currEnd = intervals[i]
            # agr overlap horha h, yeh curr Interval remove hojayega
            # toh prevEnd jidhr h udhr hi thik h
            if prevEnd > currStart:
                count += 1
            else:
                # overlap nhi horha, prevEnd bdha skte h
                prevEnd = currEnd
        
        return count