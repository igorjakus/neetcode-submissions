class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        available = grid

        def dfs(row, col):
            nonlocal island_area

            if not available[row][col]:
                return
            
            available[row][col] = False
            island_area += 1

            for (dr, dc) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                r, c = (row + dr), (col + dc)
                if 0 <= r < n and 0 <= c < m:
                    dfs(r, c) 

        island_area = 0
        max_island_area = 0
        for row in range(n):
            for col in range(m):
                if available[row][col]:
                    dfs(row, col)
                max_island_area = max(max_island_area, island_area)
                island_area = 0
    
        return max_island_area
