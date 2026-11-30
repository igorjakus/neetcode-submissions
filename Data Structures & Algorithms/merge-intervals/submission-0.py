class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # [1, 3]
        # [4, 5]
        # [0, 0]
        # [3, 4]
        # -> [1, 5]

        result = []
        intervals.sort()
        start_prev, end_prev = intervals[0]
        for i in range(1, len(intervals)):
            start, end = intervals[i]
            if max(start, start_prev) <= min(end, end_prev):
                start_prev = min(start, start_prev)
                end_prev = max(end, end_prev)
            else:
                result.append((start_prev, end_prev))
                start_prev = start
                end_prev = end

        result.append((start_prev, end_prev))
        
        return result