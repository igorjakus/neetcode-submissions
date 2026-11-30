"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def intersect(self, l1, r1, l2, r2) -> bool:
        return max(l1, l2) < min(r1, r2)

    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        for i in range(len(intervals)):
            l1, r1 = intervals[i].start, intervals[i].end

            for j in range(len(intervals)):
                if i == j:
                    continue

                l2, r2 = intervals[j].start, intervals[j].end
                if self.intersect(l1, r1, l2, r2):
                    return False

        return True
                                                
