class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        remove = 0
        intervals.sort(key=lambda a:a[0])
        end = intervals[0][1]

        for times in intervals[1:]:
            start = times[0]
            if start < end:
                remove += 1
                end = min(times[1],end)
            else:
                end = times[1]
        
        return remove
