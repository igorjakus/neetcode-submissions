import heapq


class Solution:
    @staticmethod
    def edges_to_adjacency_list(N : int, edges: List[List[int]]) -> List[List[int]]:
        adj = [[] for _ in range(N + 1)]
        for u, v, w in edges:
            adj[u].append((v, w))
        return adj

    @staticmethod
    def dijkstra(source: int, N: int, adj: List[List[int]]) -> List[int]:
        dist = [float("inf")] * (N + 1)
        pq = [(0, source)]

        while pq:
            d, u = heapq.heappop(pq)
            
            if dist[u] < float("inf"):
                continue

            dist[u] = d

            for (v, w) in adj[u]:
                heapq.heappush(pq, (d + w, v))

        return dist
    
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        """ 
        Let's do Dijkstra Algorithm and get max time to reach some node
        """
        adj = self.edges_to_adjacency_list(n, times)
        times_to_reach_node = self.dijkstra(k, n, adj)
        delay = max(times_to_reach_node[1:])
        print(times_to_reach_node)
        return delay if delay < float("inf") else -1

