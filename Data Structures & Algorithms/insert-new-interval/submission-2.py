class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        def merge(interval1: list[int], interval2: list[int]) -> list[int]:
            left = min(interval1[0], interval2[0])
            right = max(interval1[1], interval2[1])
            return [left, right]

        def overlap(interval1: list[int], interval2: list[int]) -> bool: 
            if not interval1 or not interval2:
                return False
            a, b = interval1
            c, d = interval2
            return max(a, c) <= min(b, d) 

        result = []

        for interval in intervals:
            if overlap(interval, newInterval):
                newInterval = merge(interval, newInterval)
            else:
                if newInterval and newInterval[1] < interval[0]:
                    result.append(newInterval)
                    newInterval = None
                result.append(interval)
        
        if newInterval:
            result.append(newInterval)

        return result
