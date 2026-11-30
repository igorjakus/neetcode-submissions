"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def intersect(self, i1, i2) -> bool:
        return max(i1.start, i2.start) < min(i1.end, i2.end)

    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True

        intervals.sort(key=lambda i: (i.start, i.end)) # O(nlogn)
        prev = intervals[0]

        for i in range(1, len(intervals)):
            curr = intervals[i]
            if self.intersect(prev, curr): 
                return False
            prev = curr
            
        return True
                                                
