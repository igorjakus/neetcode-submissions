class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}

        for i, x in enumerate(nums):
            diff = target - x
            if diff in prevMap:
                return [prevMap[diff], i]
            
            if x not in prevMap:
                prevMap[x] = i
        