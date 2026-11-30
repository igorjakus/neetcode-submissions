class Solution:
    def rob_line(self, nums: List[int]) -> int:
        N = len(nums)

        if N == 0:
            return 0
        elif N == 1 or N == 2:
            return max(nums)

        dp = [0] * 3
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, N):
            dp[2] = max(dp[1], dp[0] + nums[i])
            dp[0], dp[1] = dp[1], dp[2]
        
        return dp[2]

    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        # we have two possibilities:
        return max(
            self.rob_line(nums[1:]),   # we don't pick 0th house
            self.rob_line(nums[:-1]),  # we pick 0th house -> can't pick last house
        )
