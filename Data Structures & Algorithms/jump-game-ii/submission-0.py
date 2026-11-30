class Solution:
    def jump(self, nums: List[int]) -> int:
        min_jumps = [float("inf")] * len(nums)

        min_jumps[0] = 0
        for i in range(len(nums)):
            for j in range(i + 1, min(i + nums[i] + 1, len(nums))):
                min_jumps[j] = min(min_jumps[i] + 1, min_jumps[j])
        
        return min_jumps[len(nums) - 1]