class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Invariants:
        # maxProd_i - max product with nums_i used
        # minProd_i - min product with nums_i used
        # result - best max product yet found

        result = nums[0]
        maxProd, minProd = 1, 1

        for num in nums:
            candidates = [num * maxProd, num * minProd, num]
            maxProd = max(candidates)
            minProd = min(candidates)
            result = max(result, maxProd)
        return result
            