# first time min heap
# n - 1 times max heap
# repeat until array is empty

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # tasks = orders to prepare (how long they stay hot)
        counts = collections.Counter(tasks)
        maxHeap = [-cnt for cnt in counts.values()]
        heapq.heapify(maxHeap)

        # a clock to check the cooldown timer written on the dishes
        time = 0
        # a place for the dishes to let cool down
        q = collections.deque()

        # when both are empty, it means all the processes have been done
        while maxHeap or q:
            # time flies, clock goes ahead
            time += 1

            # chef's table
            if maxHeap:
                # - 3 + 1 = -2, it means we still wait 2 more cycles for it.
                # chef ne time leke pyaar se cook kiya (1 +) 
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