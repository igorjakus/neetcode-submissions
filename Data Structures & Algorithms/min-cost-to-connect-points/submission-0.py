class UnionFind:
    def __init__(self, N):
        self.parent = [i for i in range(N)]
        self.size = [1] * N

    def union(self, i, j):
        fi = self.find(i)
        fj = self.find(j)

        if self.size[fi] < self.size[fj]:
            fi, fj = fj, fi
        
        self.parent[fj] = fi
        self.size[fi] += self.size[fj]
    
    def find(self, i):
        # FIXME:
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

class Solution:
    def distance(self, p1, p2):
        x1, y1 = p1
        x2, y2 = p2
        return abs(x1 - x2) + abs(y1 - y2)

    def generateAllEdges(self, points: List[List[int]]) -> tuple[float, int, int]:
        edges = []
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                edges.append((self.distance(points[i], points[j]), i, j))
        return edges

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        uf = UnionFind(len(points))
        
        edges = self.generateAllEdges(points)  # O(n^2)
        edges.sort()  # O(n^2 log(n^2)) = O(n^2 log(n))

        cost = 0

        for (d, i, j) in edges:
            fi = uf.find(i)
            fj = uf.find(j)

            if fi != fj:
                uf.union(fi, fj)
                cost += d
        
        return cost

            