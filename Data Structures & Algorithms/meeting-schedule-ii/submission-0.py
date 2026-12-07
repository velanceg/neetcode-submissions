"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        new_intervals = []
        for i in range(len(intervals)):
            new_intervals.append((intervals[i].start, 1))
            new_intervals.append((intervals[i].end, -1))
        
        new_intervals.sort()
        required_days = 0
        res = 0

        for interval in new_intervals:
            if interval[1]==1:
                required_days += 1
                res = max(res, required_days)
            else:
                required_days -= 1
        
        return res
