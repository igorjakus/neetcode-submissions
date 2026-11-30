class Solution:
    def distance(self, p1, p2) -> int:
        x1, y1 = p1
        x2, y2 = p2
        return abs(x1 - x2) + abs(y1 - y2)

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        distances = [float("inf")] * N
        visited = [False] * N

        cost = 0
        node = 0
        for _ in range(N - 1):
            visited[node] = True
            
            next_node = None
            for i in range(N):
                if visited[i]:
                    continue

                node_dist = self.distance(points[node], points[i])
                distances[i] = min(distances[i], node_dist)
                if next_node is None or distances[i] < distances[next_node]:
                    next_node = i
                 
            cost += distances[next_node]
            node = next_node

        return cost