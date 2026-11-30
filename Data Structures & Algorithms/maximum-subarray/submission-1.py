class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float("-inf")
        curr_sum = 0

        for i in range(len(nums)): # O(n)
            curr_sum += nums[i]
            max_sum = max(curr_sum, max_sum)
            
            if curr_sum <= 0:
                curr_sum = 0

        return max_sum


        # prefix_sum = [0]
        # for num in nums: # O(n) time and memory
        #     prefix_sum.append(num + prefix_sum[-1])

        # max_sum = nums[0]
        # for start in range(len(nums)): # O(n)
        #     for end in range(start, len(nums)): # O(n)
        #         curr_sum = prefix_sum[end + 1] - prefix_sum[start] # O(1)
        #         max_sum = max(max_sum, curr_sum)
        # return max_sum

        # O(n^2 + n) = O(n^2) time
        # O(n) memory