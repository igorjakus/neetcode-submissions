class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = [False] * n

        def dfs(v: int, p: int) -> bool:
            if visited[v]:
                return False

            visited[v] = True

            for u in adj[v]:
                if u == p:
                    continue

                if not dfs(u, v):
                    return False

            return True 

        return dfs(0, -1) and all(visited)