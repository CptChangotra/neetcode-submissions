# maxHeap exercise
# smash the two max weighted stones
# if same weight, both are gone
# else, the two are replaceed with a stone weighing their difference.

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = []
        for stone in stones:
            heapq.heappush(maxHeap, -stone)

        while len(maxHeap) >= 2:
            x, y = -heapq.heappop(maxHeap), -heapq.heappop(maxHeap)
            if x == y: continue
            else: heapq.heappush(maxHeap, -(abs(y - x)))

        return 0 if len(maxHeap) == 0 else -(maxHeap[0])