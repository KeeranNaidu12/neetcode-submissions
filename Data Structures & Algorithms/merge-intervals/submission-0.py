class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda a:a[0])
        result = []
        current = intervals[0]
        result.append(current)

        for i in range(1,len(intervals)):
            next = intervals[i]
            if next[0] <= current[1]:
                current[1] = max(next[1],current[1])
            else:
                current = next
                result.append(current)
        
        return result
