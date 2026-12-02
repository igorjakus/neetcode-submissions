from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [float("-inf"), nums[0]]  # min value for given length

        for i in range(1, len(nums)):
            length = bisect_left(dp, nums[i])

            if len(dp) < length+1:
                dp.append(nums[i])
            else:
                dp[length] = min(dp[length], nums[i])
            
        return len(dp) - 1

    # nums               = [1, 3, 6, 7, 8, 4, 9, 5, 6]
    # dp                 = [1, 2, 3, 4, 5, 3, 6, ?, ?]
    # min_val_for_length = [1, 3, 4, 7, 8, 9]