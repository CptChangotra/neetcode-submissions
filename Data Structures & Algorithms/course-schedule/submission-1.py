class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            adj[crs].append(pre)

        # 0 = Unvisited
        # 1 = Visiting
        # 2 = Visited
        visited = {}

        def hasCycle(u):
            visited[u] = 1

            for v in adj[u]:
                if visited.get(v, 0) == 0 and hasCycle(v): return True
                elif visited.get(v, 0) == 1: return True
            
            visited[u] = 2
            return False

        for s in range(numCourses):
            if visited.get(s, 0) == 0:
                if hasCycle(s): return False
        
        return True
                