# mst problem: minimum bridges needed to ensure full coverage
# since all the nodes are connected, use prim. Dense
# points = [x, y]

import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        adj = {i: [] for i in range(N)}

        for i in range(N):
            x1, y1 = points[i]
            for j in range(i + 1, N):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                # for an undirected graph, add reverse waay
                adj[i].append([dist, j])
                adj[j].append([dist, i])

        res = 0
        visited = set()
        minH = [[0, 0]]

        while len(visited) < N:
            cost, node = heapq.heappop(minH)

            if node in visited: continue

            res += cost
            visited.add(node)

            for neiCost, nei in adj[node]:
                if nei not in visited:
                    heapq.heappush(minH, [neiCost, nei])

        return res
