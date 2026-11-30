class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        xs = sorted(nums)
        max_seq, seq = 1, 1
        last = xs[0]

        for i in range(1, len(xs)):
            if xs[i] - last == 1:
                seq += 1
                max_seq = max(max_seq, seq)
            elif xs[i] - last != 0:
                seq = 1
            
            last = xs[i]
        
        return max_seq
    