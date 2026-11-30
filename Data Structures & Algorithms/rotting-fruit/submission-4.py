from collections import deque

class Solution:
    def bfs(self, rotten: list, visited: set, grid: List[List[int]]):
        # multisource bfs
        queue = deque([])
        
        for fruit in rotten:
            visited.add(fruit)
            queue.append((fruit, 0))
        
        while queue:
            fruit, week = queue.popleft()

            for offset in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                y = fruit[0] + offset[0]
                x = fruit[1] + offset[1]
                
                if 0 <= y < len(grid) and 0 <= x < len(grid[0]):
                    if (y, x) not in visited and grid[y][x] == 1:
                        queue.append(((y, x), week + 1))
                        visited.add((y, x ))
            
            if not queue:
                return week


            

    def orangesRotting(self, grid: List[List[int]]) -> int:
        rotten = []
        fresh = []
        
        rows, columns = len(grid), len(grid[0])
        for row in range(rows):
            for col in range(columns):
                if grid[row][col] == 1:
                    fresh.append((row, col))
                elif grid[row][col] == 2:
                    rotten.append((row, col))
        
        if not rotten and not fresh:
            return 0

        if not rotten and fresh:
            return -1
        
        made_rotten = set()
        time_taken = self.bfs(rotten, made_rotten, grid)

        for fruit in fresh:
            if fruit not in made_rotten:
                return -1
        
        return time_taken


