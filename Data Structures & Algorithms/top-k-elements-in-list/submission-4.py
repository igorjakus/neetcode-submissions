class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1

        n = len(nums)
        buckets = [[] for _ in range(n + 1)]
        for num, cnt in freq.items():
            buckets[cnt].append(num)
        
        top_k = []
        for i in range(n, -1, -1):
            for x in buckets[i]:
                top_k.append(x)
                if len(top_k) == k:
                    return top_k
        
        return top_k  # shouldn't happen
        
        