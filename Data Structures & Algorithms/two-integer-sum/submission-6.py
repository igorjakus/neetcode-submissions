class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, x in enumerate(nums):
            hashmap[x] = i
        
        for i, x in enumerate(nums):
            diff = target - x
            if diff in hashmap and hashmap[diff] != i:
                return [i, hashmap[target - x]]
