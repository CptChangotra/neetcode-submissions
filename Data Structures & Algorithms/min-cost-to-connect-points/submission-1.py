# mst problem: minimum bridges needed to ensure full coverage
# since all the nodes are connected, use prim. Dense
# points = [x, y]

import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        adj = {i: [] for i in range(N)}

        # takes O(n^2) as compute all the edges possible between n nodes
        for i in range(N):
            x1, y1 = points[i]
            for j in range(i + 1, N):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                # for an undirected graph, add reverse waay
                adj[i].append([dist, j])
                adj[j].append([dist, i])

        # minimum number of edges needed to stay connected
        res = 0
        visited = set()
        # first node has no cost/weight
        minH = [[0, 0]]

        # only explore enough to connect all nodes
        while len(visited) < N:
            cost, node = heapq.heappop(minH)
            # heap operations return the least costing node in O(log n)

            if node in visited: continue

            # we needed one more edge, increase res
            res += cost
            visited.add(node)

            # now cling onto the hand of the elder and explore the world
            for neiCost, nei in adj[node]:
                if nei not in visited:
                    heapq.heappush(minH, [neiCost, nei])

        return res
