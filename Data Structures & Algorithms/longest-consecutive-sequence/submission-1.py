class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        max_seq = 0

        for x in nums:
            if x - 1 not in nums:
                y = x
                while y in nums:
                    y += 1
                    max_seq = max(max_seq, y - x) 
        return max_seq
