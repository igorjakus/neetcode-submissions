class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)

        for num in nums:
            counter[num] += 1
        
        most_frequent = [k for k, v in sorted(counter.items(), key=lambda x: x[1], reverse=True)]
        return most_frequent[:k]