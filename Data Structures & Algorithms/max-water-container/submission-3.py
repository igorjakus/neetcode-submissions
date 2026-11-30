class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = best_left = 0
        right = best_right = len(heights) - 1
        best_val = -float("inf")

        while left < right:
            val = min(heights[left], heights[right]) * (right - left)
            if val > best_val:
                best_val = val
                best_left = left
                best_right = right
            
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return best_val
