import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.minH = []
        for num in nums:
            heapq.heappush(self.minH, num)
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush(self.minH, val)
        
        if self.k > len(self.minH): return -1
        
        while len(self.minH) > self.k:
            heapq.heappop(self.minH)

        return self.minH[0]
