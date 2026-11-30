class DSU:
    def __init__(self, N: int):
        self.parent = [i for i in range(N + 1)]
        self.size = [1 for i in range(N + 1)]

    def _union(self, u: int, v: int) -> None:
        pu = self._find(u)
        pv = self._find(v)

        if pu == pv:
            return

        if self.size[pv] > self.size[pu]:
            self.parent[pu] = pv
            self.size[pu] += self.size[pv]
        else:
            self.parent[pv] = pu
            self.size[pv] += pu

    def _find(self, u: int) -> int:
        if self.parent[u] == u:
            return u
        
        self.parent[u] = self._find(self.parent[u])
        return self.parent[u]

    def creates_cycle(self, u: int, v: int) -> bool:
        return self._find(u) == self._find(v)

    def add_edge(self, u: int, v: int) -> None:
        return self._union(u, v)

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        N = len(edges)
        dsu = DSU(N)
        
        for u, v in edges:
            if dsu.creates_cycle(u, v):
                return [u, v]
            dsu.add_edge(u, v)
        
        raise ValueError("No redundant connection in given graph!")