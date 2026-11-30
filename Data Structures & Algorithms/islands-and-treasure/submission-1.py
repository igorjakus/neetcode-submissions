from collections import deque


class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        M, N = len(grid), len(grid[0])

        def in_border(r: int, c: int) -> bool:
            return 0 <= r < M and 0 <= c < N

        # 1. Find treasure chests and banned water cells
        banned = []
        treasure_chests = []
        for i in range(M):
            for j in range(N):
                if grid[i][j] == 0:
                    treasure_chests.append((i, j))
                elif grid[i][j] == -1:
                    banned.append((i, j))

        # 2. Multisource BFS from treasure chests
        queue = deque((i, j, 0) for i, j in treasure_chests)

        # in production it's better to use an array probably
        visited = set(treasure_chests + banned)  

        while queue:
            i, j, dist = queue.popleft()
            for di, dj in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                r, c = i + di, j + dj
                if in_border(r, c) and (r, c) not in visited:
                    visited.add((r, c))
                    grid[r][c] = dist + 1
                    queue.append((r, c, dist + 1))

