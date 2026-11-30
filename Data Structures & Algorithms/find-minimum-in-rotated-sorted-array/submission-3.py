class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[left] <= nums[mid] <= nums[right]:
                return nums[left]

            if mid == left or mid == right:
                return min(nums[left], nums[right])

            if nums[left] < nums[mid]:
                left = mid
            else:
                right = mid

        return nums[left]
        # 3 4 5 6 7 1 2
        # 6 7 1 2 3 4 5

# at least two of {l, m, r} will be in the same sorted segment
