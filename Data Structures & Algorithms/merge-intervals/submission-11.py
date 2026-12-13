class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort()
        res = []
        curStart,curEnd = intervals[0]

        for start,end in intervals[1:]:
            if start <= curEnd:
                curEnd = max(curEnd,end)
            else:
                res.append([curStart,curEnd])
                curStart,curEnd = start,end
            
        res.append([curStart,curEnd])
        return res

            

            