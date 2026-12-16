import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []
        for x, y in points:
            dist = (math.sqrt((x)**2 + (y)**2))
            heapq.heappush(maxHeap, (-dist, [x, y]))

        while len(maxHeap) > k:
            heapq.heappop(maxHeap)

        return [pair[1] for pair in maxHeap]