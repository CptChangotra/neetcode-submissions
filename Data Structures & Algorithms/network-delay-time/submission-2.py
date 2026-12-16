# n = number of nodes
# vertices = n - 1
# k source
# return the minimum time required to reach all nodes
# if some node is unreachable, return -1

import collections
import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dist = {i: float('inf') for i in range(1, n + 1)}
        dist[k] = 0
        visited = set()

        adj = collections.defaultdict(list)

        # made an adjacency list graph
        # list u has all the neighbours with their weights (v, w)
        for u, v, w in times:
            adj[u].append((v, w))

        # min heap for efficient minimum distance extractions
        # starting point has the weight of zero
        pq = [(0, k)]

        while pq:
            currW, currN = heapq.heappop(pq)

            # don't visit if it takes longer than usual
            if currW > dist[currN]: continue

            # relax logic
            # neiW is the edge weight from u to nei
            for nei, neiW in adj[currN]:
                # new distance = distance travelled so far + distance to travel
                newD = currW + neiW
                
                # if visiting for the first time OR found shorter path
                # update the distance and push to heap for later traversal
                if newD < dist[nei]:
                    dist[nei] = newD
                    heapq.heappush(pq, (newD, nei))

        # time required to reach the last node -> all nodes have been reached by now
        maxTime = max(dist.values())

        return maxTime if maxTime != float('inf') else -1
