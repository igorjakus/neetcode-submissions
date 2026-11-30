class Solution:
    def canJump(self, nums: List[int]) -> bool:
        can_reach = [False] * len(nums)

        can_reach[0] = True
        for i in range(len(nums)):
            if can_reach[i]:
                for jump in range(1, nums[i] + 1):
                    if i + jump < len(nums):
                        can_reach[i + jump] = True

        return can_reach[len(nums) - 1]