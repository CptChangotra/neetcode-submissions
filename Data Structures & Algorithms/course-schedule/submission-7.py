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
            # discorvered at time = n
            discovered[c] = time
            time += 1

            for preq in adj[c]:
                # not been visited yet
                # agr nhi padha, toh abb usse pdhenge
                if discovered[preq] == 0: dfs(preq)
                # visited but not finished, hence failed/loop, no preq -> no course
                # yah toh kr rha hu, yah toh so far pass nhi kiya
                # toh prereq fulfil nhi hui
                elif finished[preq] == 0: hasCycle = True
            
            # finished at time = n + 1 (updated at line 17)
            finished[c] = time
            # next course is discovered at n + 2
            time += 1

        # hr course dekhenge
        for c in range(numCourses):
            # wow new course! chalo dekhke h kr skta hu yah nhi xD
            if discovered[c] == 0:
                dfs(c)
        
        # loop milgya agr, mtlb nhi kr skta :(
        return not hasCycle
                