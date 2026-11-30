class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        visited = set()

        def dfs(v: int) -> None:
            if v in visited:
                return

            visited.add(v)

            for u in graph[v]:
                dfs(u)

        result = 0
        for v in range(n):
            if v not in visited:
                result += 1
                dfs(v)
            
        return result