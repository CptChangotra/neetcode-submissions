from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid: return 0

        rows, cols = len(grid), len(grid[0])
        visited = set()
        maxArea = 0

        def bfs(r, c):
            q = collections.deque()
            q.append((r, c))
            visited.add((r, c))
            currArea = 1

            while q:
                currR, currC = q.popleft()
                for offsetX, offsetY in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                    newR, newC = currR + offsetX, currC + offsetY
                    if (0 <= newR < rows and 0 <= newC < cols and 
                        (newR, newC) not in visited and grid[newR][newC] == 1):
                        q.append((newR, newC))
                        visited.add((newR, newC))
                        currArea += 1
            return currArea

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    maxArea = max(maxArea, bfs(r, c))

        return maxArea
