import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        for x, y in points:
            dist = (math.sqrt((x)**2 + (y)**2))
            heapq.heappush(minHeap, (-dist, [x, y]))

        while len(minHeap) > k:
            heapq.heappop(minHeap)

        return [pair[1] for pair in minHeap]