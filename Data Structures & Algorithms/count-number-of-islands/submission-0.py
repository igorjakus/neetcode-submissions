class Solution:
    @staticmethod
    def visit_neighbours(start: tuple, grid: List[List[str]], visited: set) -> bool:
        rows, columns = len(grid), len(grid[0])
        stack = [start]
        visited.add(start)

        while stack:
            point = stack.pop()
            
            for dp in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                y, x = point[0] + dp[0], point[1] + dp[1]

                if 0 <= y < rows and 0 <= x < columns:
                    if grid[y][x] == '1' and (y, x) not in visited:    
                        stack.append((y, x))
                        visited.add((y, x))


    
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, columns = len(grid), len(grid[0])
        visited = set()

        counter = 0
        for row in range(rows):
            for col in range(columns):
                point = (row, col)
                if grid[row][col] == '0' or point in visited:
                    continue

                self.visit_neighbours(point, grid, visited)
                counter += 1
        
        return counter