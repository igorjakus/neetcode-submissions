from typing import List

class Solution:
    # def trap(self, heights: List[int]) -> int:
    #     total = 0
    #     parts = self.split(heights)
    #     for left, right, height in parts.items():
    #         total += self.calc(left, right, heights)
    #     return total

    def trap(self, heights: List[int]):
        max_left = self.get_max_left(heights)
        max_right = self.get_max_right(heights)
        
        sum = 0
        for i in range(len(heights)):
            height = min(max_left[i], max_right[i])
            sum += max(0, height - heights[i])
        return sum

    def get_max_left(self, heights: List[int]) -> List[int]: 
        max_left = [0] * len(heights)
        for i in range(1, len(heights)):
            max_left[i] = max(max_left[i-1], heights[i-1])
        return max_left

    def get_max_right(self, heights: List[int]) -> List[int]: 
        max_right = [0] * len(heights)
        for i in range(len(heights) - 2, -1, -1):
            max_right[i] = max(max_right[i+1], heights[i+1])
        return max_right