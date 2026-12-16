# bfs to return the number of rounds needed to rot them all
# 0 cannot traverse
# 1 can traverse
# 2 rotten / already visited
from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if grid == None: return 0

        rows, cols = len(grid), len(grid[0])
        # counter of fresh needed as you are interting concurrently in place
        fresh = 0
        # rounds
        time = 0
        q = deque()

        for r in range(rows):
            for c in range(cols):
                if r < rows and c < cols and grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        # clouds created during cloud creation only processed in n tick
        # clouds craeted during incident phase processed in n+1 tick
        # fresh serves like a isIncidentPhase boolean check
        while q and fresh > 0:
            # creates the snapshot of the initial rotten fruits.
            # hence processes only the initial, not the after incident ones
            for _ in range(len(q)):
                currR, currC = q.popleft()
                for offsetX, offsetY in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                    newR, newC = currR + offsetX, currC + offsetY
                    if 0 <= newR < rows and 0 <= newC < cols \
                        and grid[newR][newC] == 1:
                        fresh -= 1
                        grid[newR][newC] = 2
                        q.append((newR,newC))
            time += 1

        return time if fresh == 0 else -1
