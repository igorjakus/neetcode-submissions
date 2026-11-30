class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return []
        if len(nums) == 1:
            return [[nums[0]]]

        ps = self.permute(nums[1:])
        
        result = []
        for p in ps: 
            for i in range(len(p) + 1):
                p_prim = p[:i] + [nums[0]] + p[i:]
                result.append(p_prim)
        return result