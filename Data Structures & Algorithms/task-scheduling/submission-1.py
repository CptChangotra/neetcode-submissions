# first time min heap
# n - 1 times max heap
# repeat until array is empty

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # list the elements on the bases of frequency
        counts = collections.Counter(tasks)
        maxHeap = [-cnt for cnt in counts.values()]
        heapq.heapify(maxHeap)

        # to keep track of CPU cycles done
        time = 0
        # to postpone a process and help idling
        q = collections.deque()

        # when both are empty, it means all the processes have been done
        while maxHeap or q:
            time += 1

            if maxHeap:
                # - 3 + 1 = -2, it means we still wait 2 more cycles for it.
                # chef ne sbse garam dish uthai
                cnt = 1 + heapq.heappop(maxHeap)
                # dish == 0, give it to the customers right away!
                # too hot to eat, isse dhakk ke queue mein rkhdo
                if cnt != 0:
                    q.append([cnt, time + n])
            
            # count == 0? abb khaa skte h
            if q and q[0][1] == time:
                # ek baar chef se check kralo, phir chef customers ko dega
                heapq.heappush(maxHeap, q.popleft()[0])

        return time