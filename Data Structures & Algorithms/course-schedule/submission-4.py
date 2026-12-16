# algodat style solution
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            adj[crs].append(pre)

        discovered = [0] * numCourses
        finished = [0] * numCourses
        time = 1
        hasCycle = False

        def dfs(c):
            nonlocal time, hasCycle
            discovered[c] = time
            time += 1

            for preq in adj[c]:
                # not been visited yet
                if discovered[preq] == 0: dfs(preq)
                # visited but not finished, hence failed/loop, no preq -> no course
                elif finished[preq] == 0: hasCycle = True
            
            finished[c] = time
            time += 1

        for c in range(numCourses):
            if discovered[c] == 0:
                dfs(c)
        
        return not hasCycle
                