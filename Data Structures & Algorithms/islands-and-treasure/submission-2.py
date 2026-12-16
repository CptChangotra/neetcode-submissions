from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if grid == None: return None

        rows, cols = len(grid), len(grid[0])
        
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))

        while q:
            currR, currC = q.popleft()
            for offsetX, offsetY in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                newR, newC = currR + offsetX, currC + offsetY
                if 0 <= newR < rows and 0 <= newC < cols \
                    and grid[newR][newC] == 2147483647:

                    grid[newR][newC] = grid[currR][currC] + 1
                    q.append((newR,newC))