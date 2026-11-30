class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        available = grid

        def dfs(row, col, island):
            if not available[row][col]:
                return
            
            available[row][col] = False
            islands_counts[island] += 1

            for (dr, dc) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                r, c = (row + dr), (col + dc)
                if 0 <= r < n and 0 <= c < m:
                    dfs(r, c, island) 

        island_number = 0
        islands_counts = defaultdict(int)
        for row in range(n):
            for col in range(m):
                if available[row][col]:
                    dfs(row, col, island_number)
                island_number += 1

        if not islands_counts:
            return 0
        return max(islands_counts.values())
