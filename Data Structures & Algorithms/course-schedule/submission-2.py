class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            adj[crs].append(pre)

        d = [0] * numCourses
        f = [0] * numCourses
        time = 1
        hasCycle = False

        def dfs(u):
            nonlocal time, hasCycle
            d[u] = time
            time += 1

            for v in adj[u]:
                if d[v] == 0: dfs(v)
                if f[v] == 0: hasCycle = True
            
            f[u] = time
            time += 1

        for s in range(numCourses):
            if d[s] == 0:
                dfs(s)
        
        return not hasCycle
                