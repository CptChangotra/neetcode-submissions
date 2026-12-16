# odd length = middle most number
# even length = sum of 2 middle most number / 2
# left side: max heap to fetch the middle
# right side: min heap to fetch the middle
# addition? the heap with the shorter length gets the addition
# elements of left-max-heap < elements of right-min-heap
# for every in or out from the left max heap, negate the values!!

class MedianFinder:

    def __init__(self):
        self.leftMaxHeap = []
        self.rightMinHeap = []

    def addNum(self, num: int) -> None:
        lmxh, rmih = self.leftMaxHeap, self.rightMinHeap
        heapq.heappush(lmxh, -num)
        largestFromLeft = -heapq.heappop(lmxh)
        heapq.heappush(rmih, largestFromLeft)
        if len(rmih) > len(lmxh):
            heapq.heappush(lmxh, -heapq.heappop(rmih))

    def findMedian(self) -> float:
        lmxh, rmih = self.leftMaxHeap, self.rightMinHeap
        l = len(lmxh) + len(rmih)
        res = 0

        if l % 2 != 0:
            res = -lmxh[0]
        else:
            leftM, rightM = -lmxh[0], rmih[0]
            res =  (leftM + rightM) / 2
        return res