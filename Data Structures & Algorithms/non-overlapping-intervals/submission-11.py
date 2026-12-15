class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        remove = 0
        intervals.sort(key=lambda a: a[0])
        end = intervals[0][1]

        for times in intervals[1:]:
            start = times[0]
            if start < end:
                end = min(times[1],end)
                remove += 1
            else:
                end = times[1]
        
        return remove

