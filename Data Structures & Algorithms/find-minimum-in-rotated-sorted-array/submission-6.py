class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[left] <= nums[mid] <= nums[right]:
                return nums[left]

            if abs(left - right) <= 1:
                return min(nums[left], nums[right])

            if nums[left] < nums[mid]:
                left = mid
            else:
                right = mid

        return nums[left]


# at least two of {l, m, r} will be in the same sorted segment

