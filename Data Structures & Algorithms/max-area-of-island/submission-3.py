class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        visited = [[not v for v in row] for row in grid]

        def dfs(row, col, island):
            if visited[row][col]:
                return
            
            visited[row][col] = True
            islands_counts[island] += 1

            for (dr, dc) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                r, c = (row + dr), (col + dc)
                if 0 <= r < n and 0 <= c < m:
                    dfs(r, c, island) 

        island_number = 0
        islands_counts = defaultdict(int)
        for row in range(n):
            for col in range(m):
                if not visited[row][col]:
                    dfs(row, col, island_number)
                island_number += 1

        if not islands_counts:
            return 0
        return max(islands_counts.values())
