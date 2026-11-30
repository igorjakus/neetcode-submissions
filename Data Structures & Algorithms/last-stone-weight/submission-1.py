class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        while stones:
            if len(stones) == 1:
                return -stones[0]

            x = -heapq.heappop(stones)
            y = -heapq.heappop(stones)

            if x != y:
                heapq.heappush(stones, -abs(x - y))
            
            if len(stones) == 0:
                return 0
