# bfs style solution

class Solution:
    def numIslands(self, grid: List[List[int]]) -> int:
        if not grid: return 0

        rows, cols = len(grid), len(grid[0])
        islands = 0
        visited = set()

        def bfs(r, c):
            queue = collections.deque()
            queue.append((r, c))
            visited.add((r, c))

            while queue:
                currR, currC = queue.popleft()

                for offsetX, offsetY in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    newR, newC = currR + offsetX, currC + offsetY

                    if (0 <= newR < rows and 0 <= newC < cols
                        and grid[newR][newC] == "1" and (newR, newC) not in visited):
                        
                        queue.append((newR, newC))
                        visited.add((newR,newC))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    islands += 1
                    bfs(r, c)

        return islands