"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)

        ends = []  # minheap

        for interval in intervals:
            if not ends or interval.start < ends[0]:
                heapq.heappush(ends, interval.end)
            
            else:
                heapq.heappushpop(ends, interval.end)
    
        return len(ends)