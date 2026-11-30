class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def backtrack(comb, comb_sum, i):
            if comb_sum == target:
                result.append(comb[:])
                return
    
            if comb_sum > target:
                return
            
            for j in range(i, len(nums)):
                comb.append(nums[j])
                backtrack(comb, comb_sum + nums[j], j)
                comb.pop()

        
        backtrack([], 0, 0)
        return result
