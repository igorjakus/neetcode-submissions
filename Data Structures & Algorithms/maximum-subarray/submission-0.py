class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        for start in range(len(nums)):
            for end in range(start, len(nums)):
                curr_sum = sum(nums[start: end + 1])
                max_sum = max(max_sum, curr_sum)
        return max_sum