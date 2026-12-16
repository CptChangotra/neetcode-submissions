# dfs with colouring

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid: return 0

        rows, cols = len(grid), len(grid[0])
        islands = 0

        # 2d grid to keep track of already visited land
        visited = [[False for _ in range(cols)] for _ in range(rows)]

        def dfs(r, c):
            # boundaries needed for edged
            if (r < 0 or c < 0 or r >= rows or c >= cols 
                # if visited, stop recursing, if you see water, stop recursing
                or visited[r][c] or grid[r][c] == "0"):
                return 

            visited[r][c] = True

            # found land? cute! now recurse in all 4 directions to expand
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and not visited[r][c]:
                    # for the first piece of land we discover, expand and explore
                    islands += 1
                    dfs(r, c)

        # this loop is iterated for each land cell in the grid
        # everytime we see water or stop recursion island += 1 says
        # we've found another graph disconnected from the current
        # or, a new island!

        return islands